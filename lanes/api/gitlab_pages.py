"""GitLab Pages. Docs: https://docs.gitlab.com/user/project/pages/

One project per article: public/index.html plus a minimal .gitlab-ci.yml whose "pages" job deploys it.
Public = public project, Pages URL from the API once the pipeline passes. Draft = private project with
the page committed but no CI file, so nothing is deployed.
Note: GitLab may require account identity verification before shared runners run pipelines.
"""
from __future__ import annotations

import time
from urllib.parse import quote

from common.env import need
from lanes.api import keycheck
from lanes.api.base import ApiError, Post, Published, call
from lanes.api.site import html_page, site_name

PLATFORM_ID = "gitlab-pages"
API = "https://gitlab.com/api/v4"
whoami = keycheck.gitlab

CI = """pages:
  stage: deploy
  image: alpine:latest
  script:
    - echo "publishing public/"
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
"""


def _h() -> dict:
    (k,) = need("GITLAB_TOKEN")
    return {"PRIVATE-TOKEN": k}


def _project(name: str, public: bool) -> dict:
    user = call("GET", f"{API}/user", headers=_h()).json()["username"]
    try:
        p = call("GET", f"{API}/projects/{quote(f'{user}/{name}', safe='')}", headers=_h()).json()
        want = "public" if public else "private"
        if p.get("visibility") != want:
            p = call("PUT", f"{API}/projects/{p['id']}", headers=_h(), json={"visibility": want}).json()
        return p
    except ApiError as e:
        if "HTTP 404" not in str(e):
            raise
    return call("POST", f"{API}/projects", headers=_h(), json={
        "name": name, "path": name, "visibility": "public" if public else "private",
        "initialize_with_readme": False, "pages_access_level": "public" if public else "private"}).json()


def _commit(pid: int, files: dict[str, str], msg: str) -> dict:
    actions = []
    for path, content in files.items():
        try:
            call("GET", f"{API}/projects/{pid}/repository/files/{quote(path, safe='')}", headers=_h(), params={"ref": "main"})
            action = "update"
        except ApiError:
            action = "create"
        actions.append({"action": action, "file_path": path, "content": content})
    return call("POST", f"{API}/projects/{pid}/repository/commits", headers=_h(),
                json={"branch": "main", "commit_message": msg, "actions": actions}).json()


def _failure(proj: dict, pipe: dict) -> str:
    """Pipeline-level failure reason (e.g. 'user not being verified'), only exposed through GraphQL."""
    q = 'query($p: ID!, $i: ID!) { project(fullPath: $p) { pipeline(iid: $i) { failureReason } } }'
    try:
        d = call("POST", "https://gitlab.com/api/graphql", headers=_h(), retry=True,
                 json={"query": q, "variables": {"p": proj["path_with_namespace"], "i": str(pipe["iid"])}}).json()
        return ((d.get("data") or {}).get("project") or {}).get("pipeline", {}).get("failureReason") or "no jobs ran"
    except ApiError:
        return "no jobs ran"


def publish(post: Post, draft: bool) -> Published:
    proj = _project(site_name(post), public=not draft)
    files = {"public/index.html": html_page(post)}
    if not draft:
        files[".gitlab-ci.yml"] = CI
    commit = _commit(proj["id"], files, f"Publish {post.content_key}")
    if draft:
        return Published(content_id=str(proj["id"]), url=proj.get("web_url"), public=False)
    pipe = None
    for _ in range(90):                      # up to ~6 minutes: shared runners can queue
        pipes = call("GET", f"{API}/projects/{proj['id']}/pipelines", headers=_h(), params={"sha": commit["id"]}).json()
        pipe = pipes[0] if pipes else None
        if pipe and pipe["status"] == "success":
            break
        if pipe and pipe["status"] in ("failed", "canceled", "skipped"):
            jobs = call("GET", f"{API}/projects/{proj['id']}/pipelines/{pipe['id']}/jobs", headers=_h()).json()
            reason = ", ".join(f"{j['name']}: {j.get('failure_reason') or j['status']}" for j in jobs) or _failure(proj, pipe)
            raise ApiError(f"GitLab pipeline {pipe['status']} ({reason}); see {pipe.get('web_url')}")
        time.sleep(4)
    else:
        raise ApiError(f"GitLab pipeline not finished after 6 minutes (status {pipe and pipe['status']}); "
                       "shared runners may need account verification")
    url = None
    for _ in range(30):                      # Pages goes live a little after the job passes
        try:
            url = call("GET", f"{API}/projects/{proj['id']}/pages", headers=_h()).json().get("url")
        except ApiError:
            url = None
        if url:
            break
        time.sleep(4)
    return Published(content_id=str(proj["id"]), url=url, public=bool(url))


def exists(content_id: str) -> bool:
    try:
        call("GET", f"{API}/projects/{content_id}", headers=_h())
        return True
    except ApiError as e:
        if "HTTP 404" in str(e):
            return False
        raise


def preview(post: Post) -> str:
    return f"project <user>/{site_name(post)} with public/index.html ({len(html_page(post))} bytes) + .gitlab-ci.yml"


def preflight() -> str:
    u = call("GET", f"{API}/user", headers=_h()).json()
    return f"{u['username']}, can_create_project={u.get('can_create_project')}, projects_limit={u.get('projects_limit')}"
