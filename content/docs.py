"""Build a client's overview documents (PDF, Word, PowerPoint) for document-upload sites.

    ./run -m content.docs --client roshan
Writes identity/assets/<client>/<client>-overview.{pdf,docx,pptx}.

Wording is plain and every fact comes from identity/<client>.yaml (brand bios and `facts`). The build stops if a fact
used below is no longer in that file, so the documents can't drift from the approved facts. Exactly one link to the
website, with the anchor text given here.
"""
from __future__ import annotations

import argparse
import base64
import html

from common.sources import ROOT
from content.build import load_pack

ANCHOR = "Roshan Afghanistan"


def sections(pack: dict) -> tuple[str, list[tuple[str, list[str]]]]:
    b = pack["brand"]
    src = " ".join([b["bio_short"], b["bio_long"], b.get("owner", ""), str(b.get("founded", "")), *b.get("facts", [])])
    for needle in ("34 provinces", "387 districts", "91%", "6 million", "$700 million", "250,000", "ISO-certified",
                   "AKFED", "B Corp", "Fortune", "Top 51", "Fast Company", "Top Ten", "eSIM", "Tez-Net", "My Roshan",
                   "business solutions", "2002"):
        if needle not in src:
            raise SystemExit(f"fact not in identity/{pack['client']}.yaml any more: {needle!r}; update content/docs.py")
    subtitle = "Company overview"
    body = [
        ("Who Roshan is", [
            f"Roshan is a communications company based in {b.get('city', 'Kabul')}, Afghanistan. Its legal name is "
            f"{b['legal_name']}, and it was founded in {b['founded']}.",
            "The company describes itself as Afghanistan's leading total communications provider. Its sole shareholder "
            "is the Aga Khan Fund for Economic Development (AKFED).",
        ]),
        ("Coverage and customers", [
            "Roshan's network reaches all 34 provinces of Afghanistan and 387 districts, cities and towns.",
            "The company reports that it covers more than 91% of the population and serves about 6 million active "
            "subscribers.",
        ]),
        ("Investment and support", [
            "Roshan says it has invested more than $700 million in the country's network.",
            "It runs its own Network Operations Center in Afghanistan, and an ISO-certified call center there that "
            "handles more than 250,000 calls a week.",
        ]),
        ("Services", [
            "4G data and call plans for individual customers.",
            "eSIM, and Tez-Net among its data offerings.",
            "Credit and data loans, and sharing between customers.",
            "Business solutions for companies.",
            "The My Roshan app for managing an account.",
        ]),
        ("Recognition", [
            "Roshan was the first company in Afghanistan to be certified as a B Corp.",
            "Fortune named it one of its Top 51 Companies Changing the World, and Fast Company listed it among the Top "
            "Ten Most Innovative Companies in Social Good.",
        ]),
    ]
    return subtitle, body


def contact_lines(pack: dict) -> list[str]:
    b = pack["brand"]
    return [f"Address: {b['address']}", f"Email: {b['email']}", f"Phone: {b['phone']}"]


# ---------- PDF (HTML printed by Chrome) ----------
def build_pdf(pack: dict, out, logo) -> None:
    from playwright.sync_api import sync_playwright
    b = pack["brand"]
    subtitle, body = sections(pack)
    logo64 = base64.b64encode(logo.read_bytes()).decode()
    e = html.escape
    pages = [f"""<section class="cover"><img src="data:image/png;base64,{logo64}" alt="Roshan logo">
        <h1>{e(b['name'])}</h1><p class="sub">{e(subtitle)}</p><p class="lead">{e(b['bio_short'])}</p></section>"""]
    groups = [body[0:2], body[2:4], body[4:5]]
    for g in groups:
        parts = []
        for title, paras in g:
            if title == "Services":
                parts.append(f"<h2>{e(title)}</h2><ul>" + "".join(f"<li>{e(p)}</li>" for p in paras) + "</ul>")
            else:
                parts.append(f"<h2>{e(title)}</h2>" + "".join(f"<p>{e(p)}</p>" for p in paras))
        pages.append("<section>" + "".join(parts) + "</section>")
    pages[-1] = pages[-1].replace("</section>", "") + (
        "<h2>Contact</h2>" + "".join(f"<p>{e(x)}</p>" for x in contact_lines(pack)) +
        f'<p class="link">More information: <a href="{e(b["target_url"])}">{ANCHOR}</a></p>'
        '<p class="note">Figures and descriptions are as published by Roshan.</p></section>')
    doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Roshan: {e(subtitle)}</title><style>
      @page {{ size: A4; margin: 22mm 20mm; }}
      body {{ font-family: 'Noto Sans', sans-serif; color: #1c1c1c; font-size: 12.5pt; line-height: 1.55; }}
      section {{ page-break-after: always; }} section:last-child {{ page-break-after: auto; }}
      .cover {{ text-align: center; padding-top: 55mm; }} .cover img {{ width: 60mm; }}
      h1 {{ font-size: 34pt; margin: 10mm 0 2mm; }} .sub {{ font-size: 16pt; color: #555; margin: 0; }}
      .lead {{ font-size: 13pt; max-width: 130mm; margin: 14mm auto 0; }}
      h2 {{ font-size: 18pt; color: #c8102e; border-bottom: 1px solid #ddd; padding-bottom: 2mm; margin-top: 10mm; }}
      a {{ color: #0b57d0; }} .note {{ color: #777; font-size: 10pt; margin-top: 12mm; }}
    </style></head><body>{''.join(pages)}</body></html>"""
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome")
        pg = br.new_page()
        pg.set_content(doc, wait_until="load")
        pg.pdf(path=str(out), format="A4", print_background=True)
        br.close()


# ---------- Word ----------
def _add_hyperlink(paragraph, url: str, text: str) -> None:
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    r_id = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    for tag, val in (("w:color", "0B57D0"), ("w:u", "single")):
        el = OxmlElement(tag)
        el.set(qn("w:val"), val)
        rpr.append(el)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    link.append(run)
    paragraph._p.append(link)


def build_docx(pack: dict, out, logo) -> None:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Mm, Pt
    b = pack["brand"]
    subtitle, body = sections(pack)
    d = Document()
    d.core_properties.title = f"{b['name']}: {subtitle}"
    d.core_properties.author = b.get("author_name", b["name"])
    d.styles["Normal"].font.size = Pt(11.5)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(str(logo), width=Mm(50))
    h = d.add_heading(b["name"], 0); h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = d.add_paragraph(subtitle); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = d.add_paragraph(b["bio_short"]); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    d.add_page_break()
    for title, paras in body:
        d.add_heading(title, 1)
        for x in paras:
            d.add_paragraph(x, style="List Bullet" if title == "Services" else None)
    d.add_heading("Contact", 1)
    for x in contact_lines(pack):
        d.add_paragraph(x)
    p = d.add_paragraph("More information: ")
    _add_hyperlink(p, b["target_url"], ANCHOR)
    d.add_paragraph("Figures and descriptions are as published by Roshan.")
    d.save(str(out))


# ---------- PowerPoint ----------
def build_pptx(pack: dict, out, logo) -> None:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.util import Inches, Pt
    b = pack["brand"]
    subtitle, body = sections(pack)
    sec = dict(body)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)

    def bullets(title: str, items: list[str]):
        s = prs.slides.add_slide(prs.slide_layouts[1])
        s.shapes.title.text = title
        tf = s.placeholders[1].text_frame
        tf.text = items[0]
        for x in items[1:]:
            tf.add_paragraph().text = x
        for para in tf.paragraphs:
            para.font.size = Pt(22)
        return s

    s = prs.slides.add_slide(prs.slide_layouts[6])     # 1. title
    s.shapes.add_picture(str(logo), Inches(5.17), Inches(0.9), height=Inches(3))
    tb = s.shapes.add_textbox(Inches(1), Inches(4.2), Inches(11.33), Inches(2.4)).text_frame
    tb.text = b["name"]; tb.paragraphs[0].font.size = Pt(48); tb.paragraphs[0].font.bold = True
    p = tb.add_paragraph(); p.text = subtitle; p.font.size = Pt(24)
    for para in tb.paragraphs:
        para.alignment = 2  # center
    bullets("Who Roshan is", sec["Who Roshan is"] + [sec["Recognition"][0]])          # 2
    bullets("Coverage and customers", sec["Coverage and customers"] + sec["Investment and support"])  # 3
    bullets("Services", sec["Services"])                                               # 4
    s = prs.slides.add_slide(prs.slide_layouts[1])                                     # 5. link
    s.shapes.title.text = "Learn more"
    tf = s.placeholders[1].text_frame
    tf.text = "Plans, coverage and services:"
    r = tf.add_paragraph().add_run(); r.text = ANCHOR
    r.hyperlink.address = b["target_url"]; r.font.color.rgb = RGBColor(0x0B, 0x57, 0xD0)
    for x in contact_lines(pack):
        tf.add_paragraph().text = x
    for para in tf.paragraphs:
        para.font.size = Pt(22)
    prs.core_properties.title = f"{b['name']}: {subtitle}"
    prs.save(str(out))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--client", required=True)
    a = ap.parse_args()
    pack = load_pack(a.client)
    logo = ROOT / pack["assets"]["logo_square"]
    outdir = ROOT / "identity" / "assets" / a.client
    for ext, fn in (("pdf", build_pdf), ("docx", build_docx), ("pptx", build_pptx)):
        out = outdir / f"{a.client}-overview.{ext}"
        fn(pack, out, logo)
        print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
