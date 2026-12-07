"""What a person still has to do before a client can publish. Never creates an account."""
from __future__ import annotations

from common.env import client_has, shared_has
from content.build import load_pack, todo_fields
from content.tier_a import MANUAL_TIER_A, MONTHLY_PLATFORMS, client_ready, missing_keys


def report(client: str) -> str:
    pack = load_pack(client)
    todos = todo_fields(pack)
    lines = [f"client: {client}"]
    lines.append(f"pack: present, approved: {bool(pack.get('approved'))}, TODO fields: {len(todos)}")
    if todos:
        lines.append("TODO in: " + ", ".join(todos))
    if not pack.get("approved"):
        lines.append("A person sets approved: true in the identity pack after reviewing the texts.")
    lines.append("")
    lines.append("Tier A publishers (client key file only; shared platform tokens are not used):")
    has = lambda key: client_has(client, key)  # noqa: E731
    for pid in MONTHLY_PLATFORMS:
        if client_ready(client, pid, has):
            lines.append(f"  {pid:18} ready")
            continue
        missing = missing_keys(client, pid, has)
        shared = [k for k in missing if "one of " not in k and shared_has(k)]
        note = "missing " + ", ".join(missing)
        if shared:
            note += ". A shared .env key exists for " + ", ".join(shared) + " but this client must have its own"
        if pid == "blogger":
            note += f". A person approves Google once: ./run oauth --platform blogger --client {client}"
        if pid == "wordpress-com":
            note += f". A person approves WordPress.com once: ./run oauth --platform wordpress-com --client {client}"
        lines.append(f"  {pid:18} needs a person — {note}")
    lines.append("")
    lines.append("Tier A sites this pipeline does not open (a person does them, or they need a captcha or a new account):")
    for pid, why in MANUAL_TIER_A:
        lines.append(f"  {pid:18} {why}")
    lines.append("")
    lines.append("Onboarding does not create accounts, solve captchas, or enter payment details.")
    return "\n".join(lines)


def main(client: str) -> int:
    print(report(client))
    return 0
