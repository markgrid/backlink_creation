import json, sys
from playwright.sync_api import sync_playwright
urls = sys.argv[1:] or ["https://www.roshan.af/"]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=False)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    for u in urls:
        pg.goto(u, wait_until="domcontentloaded", timeout=60000)
        try: pg.wait_for_load_state("networkidle", timeout=30000)
        except Exception: pass
        pg.wait_for_timeout(4000)
        d = pg.evaluate("""() => ({
          url: location.href, title: document.title,
          canonical: document.querySelector('link[rel=canonical]')?.href || null,
          desc: document.querySelector('meta[name=description]')?.content || null,
          text: document.body.innerText.slice(0, 6000),
          imgs: [...document.querySelectorAll('img')].slice(0,15).map(i => [i.alt, i.src]),
          links: [...new Set([...document.querySelectorAll('a[href]')].map(a => a.href))].slice(0, 150)
        })""")
        print(json.dumps(d, ensure_ascii=False, indent=1))
        pg.screenshot(path=f"out/brand/{u.rstrip('/').split('/')[-1] or 'home'}.png")
    b.close()
