import glob, sys
from playwright.sync_api import sync_playwright

files = sorted(glob.glob("out/slide*.svg"))
pages = "".join(f'<div class="p">{open(f).read()}</div>' for f in files)
html = f'''<html><head><style>
@page {{ size: 1280px 720px; margin: 0; }}
html,body {{ margin:0; padding:0; }}
.p {{ width:1280px; height:720px; page-break-after: always; overflow:hidden; }}
.p:last-child {{ page-break-after: auto; }}
svg {{ display:block; }}
</style></head><body>{pages}</body></html>'''
open("out/deck.html", "w").write(html)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1280, "height": 720})
    pg.goto("file:///home/claude/slides/out/deck.html")
    pg.wait_for_timeout(500)
    if "png" in sys.argv:
        for i, f in enumerate(files):
            pg.locator(".p").nth(i).screenshot(path=f"out/png{i+1:02d}.png")
    pg.pdf(path="out/slides.pdf", width="1280px", height="720px", print_background=True)
    b.close()
