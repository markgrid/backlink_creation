"""The five own blog sites (llm-blog). Ids and domains are public; write tokens are looked up by name at run time.

Each site is its own Sanity project. A post is a Sanity `post` document (_id `post-<slug>`). The sites are static, so a
new post shows up after the site's next rebuild (see publish.rebuild).
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Site:
    id: str
    name: str
    domain: str
    sanity_project: str
    desk: str          # byline the site already uses (an editorial desk, not an invented person)
    desk_bio: str
    theme: str         # what the site is about: posts must fit it

    @property
    def origin(self) -> str:
        return f"https://www.{self.domain}"

    @property
    def token_name(self) -> str:
        return f"SANITY_API_WRITE_TOKEN_{self.id.upper()}"

    def url(self, slug: str) -> str:
        return f"{self.origin}/blog/{slug}"


SITES: dict[str, Site] = {s.id: s for s in [
    Site("marketingsignaljournal", "Marketing Signal Journal", "marketingsignaljournal.info", "pr7ex30k",
         "Editorial Desk", "The Marketing Signal Journal editorial desk writes practitioner-style notes on marketing in the AI era.",
         "practitioner stories from the AI marketing transition"),
    Site("aicitationreport", "AI Citation Report", "aicitationreport.blog", "p0vrj4w2",
         "Citation Desk", "The Citation Desk tracks how AI answer engines use and cite company information.",
         "industry reports on AI adoption and how AI assistants cite brands"),
    Site("socialsignalreview", "Social Signal Review", "socialsignalreview.info", "c5b6f9k7",
         "Review Studio", "Review Studio looks at how social and community signals shape brand visibility.",
         "how social signals drive brand visibility"),
    Site("geobenchmark", "GeoBenchmark", "geobenchmark.info", "zh9sn39x",
         "Benchmark Desk", "The Benchmark Desk writes about measuring brand performance in generative and AI search.",
         "generative-engine optimisation (GEO) measurement and benchmarks"),
    Site("airesearchguide", "AI Research Guide", "airesearchguide.info", "ndnok6gb",
         "Guide Editors", "The Guide Editors explain measurement methods for AI and marketing research.",
         "research methodology for AI and marketing measurement"),
]}
