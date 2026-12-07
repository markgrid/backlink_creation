import json
from common import llm

FACTS = """Source: roshan.af (About Us and Contact pages, read 2026-11-16). Use ONLY these facts.
- Roshan (Telecom Development Company Afghanistan LLC) is Afghanistan's leading total communications provider.
- Covers all 34 provinces, 387 districts, cities and towns; reaches more than 91% of the population; ~6 million active subscribers.
- More than $700 million invested in Afghanistan to date.
- Employs ~900 people directly (99% Afghan nationals, 15% women); ~45,000 indirect jobs.
- Sole shareholder: Aga Khan Fund for Economic Development (AKFED), part of the Aga Khan Development Network (AKDN).
- Runs a Network Operations Center and an ISO-certified call center inside Afghanistan handling 250,000+ calls a week; customer care in Dari, Pashto and English, 6 AM-10 PM, 7 days; ~97% response rate.
- First company in Afghanistan certified as a B-Corp. Customer Care, Technology and Sales were the first in Afghanistan with ISO-9001:2008 certification.
- Named by Fortune among the Top 51 Companies Changing the World; Fast Company ranked it among the Top Ten Most Innovative Companies in Social Good.
- Site tagline: "Fastest 4G Network in Afghanistan". Services: 4G data and call plans, eSIM (110 AFN new, 60 AFN conversion), Tez-Net, credit/data loans and sharing, business solutions, My Roshan app (multiple accounts, top-up, real-time usage).
- Community: Ramadan 2026 support to 3,000+ families across all provinces; sponsor of the Afghanistan Champions League ("Gam ba Gam" season 2).
"""

PROMPT = f"""Write an informative article (650-850 words, Markdown) for a general tech/business blog audience:
how mobile connectivity is being built out in Afghanistan, using Roshan as the case study.
Rules:
- Use only the facts below. No invented numbers, quotes, dates or claims. No superlatives beyond what the facts say
  (you may say the site calls itself the "fastest 4G network in Afghanistan", attributed).
- Neutral, useful tone; not an advert. No call-to-action spam, no emojis.
- Include the literal token [[link]] exactly once, in a natural sentence where the reader would want Roshan's site
  (it becomes a link with the anchor text "Roshan").
- Use 3-5 H2 (##) subheadings. Do not include the title in the body.
Return JSON only: {{"title": "...", "body": "..."}} - title under 80 characters.

{FACTS}"""

msg = llm.chat([{"role": "user", "content": PROMPT}], role="content",
               response_format={"type": "json_object"}, max_tokens=3000, temperature=0.6)
txt = msg["content"].strip()
if txt.startswith("```"):
    txt = txt.split("\n", 1)[1].rsplit("```", 1)[0]
d = json.loads(txt)
json.dump(d, open("out/brand/article-draft.json", "w"), ensure_ascii=False, indent=1)
print("TITLE:", d["title"]); print("WORDS:", len(d["body"].split()), "| [[link]] count:", d["body"].count("[[link]]")); print(); print(d["body"])
