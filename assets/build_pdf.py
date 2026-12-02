#!/usr/bin/env python3
"""GenEthic deck -> PDF pixel-perfect.
Renderizza ogni <section class="slide"> come PNG 2x (con i font caricati) e
impacchetta in un PDF 1280x720 identico all'HTML.

Uso:  python3 build_pdf.py [index.html] [output.pdf]
Default: index.html -> deck.pdf  (nella cartella dello script/HTML)

Requisiti: playwright + Pillow  ->  pip install playwright pillow
Serve un Chrome/Chromium di sistema (nessun download di browser Playwright):
  - Linux:   chromium-browser / chromium / google-chrome
  - macOS:   /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
  - Windows: chrome.exe (Program Files) — oppure imposta CHROME_PATH
"""
import os, sys, shutil, subprocess
from playwright.sync_api import sync_playwright
try:
    from PIL import Image  # noqa: F401  (facoltativo)
except ImportError:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "index.html")
OUT_PDF = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(os.path.dirname(HTML), "deck.pdf")
SHOTS_DIR = os.path.join(os.path.dirname(HTML), ".shots")
os.makedirs(SHOTS_DIR, exist_ok=True)
SCALE = 2  # 1280x720 -> 2560x1440 per slide


def find_chrome():
    if os.environ.get("CHROME_PATH") and os.path.exists(os.environ["CHROME_PATH"]):
        return os.environ["CHROME_PATH"]
    import glob
    for g in sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome")), reverse=True):
        return g
    for c in ("chromium-browser", "chromium", "google-chrome", "google-chrome-stable", "chrome"):
        p = shutil.which(c)
        if p:
            return p
    for p in (
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ):
        if os.path.exists(p):
            return p
    raise SystemExit("Chrome/Chromium non trovato. Installa Chrome o imposta CHROME_PATH.")


def main():
    chrome = find_chrome()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=chrome)
        page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=SCALE)
        page.goto("file://" + HTML, wait_until="networkidle")
        page.emulate_media(media="print")   # slide a tutta pagina, niente radius/ombre body
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(600)
        slides = page.locator(".slide")
        n = slides.count()
        print(f"Trovate {n} slide")
        paths = []
        for i in range(n):
            fp = os.path.join(SHOTS_DIR, f"slide_{i+1:02d}.png")
            slides.nth(i).screenshot(path=fp)
            paths.append(fp)
            print(f"  slide {i+1}/{n} -> {os.path.basename(fp)}")
        browser.close()

    # impagina le PNG e stampa con Chrome headless (nessuna ricompressione)
    print_html = os.path.join(SHOTS_DIR, "print.html")
    body = "".join(f'<img src="{os.path.basename(fp)}">' for fp in paths)
    css = ("@page{size:1280px 720px;margin:0}*{margin:0;padding:0}"
           "img{display:block;width:1280px;height:720px;page-break-after:always}")
    with open(print_html, "w") as f:
        f.write(f"<!doctype html><meta charset=utf-8><style>{css}</style>{body}")
    subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={OUT_PDF}", "file://" + print_html],
                   check=True, capture_output=True)
    print(f"\nPDF: {OUT_PDF}  ({os.path.getsize(OUT_PDF)//1024} KB, {len(paths)} pagine)")


if __name__ == "__main__":
    main()
