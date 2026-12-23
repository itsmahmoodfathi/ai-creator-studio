#!/usr/bin/env python3
"""Build a carousel from slides.json: HTML per slide -> PNG per slide -> one image-only PDF.

Usage: python3 carousel.py slides.json OUTDIR [--brand studio/brand.json] [--template slide.html]
A slide.html next to slides.json is used instead of the default design.
HTML becomes PNG with the Chrome or Edge already on the computer, or with Playwright when it is installed.
Without any browser it stops after writing the HTML files, which you can open and screenshot yourself.
The PDF holds only the PNG images, so no font file is ever embedded in it.
"""
import argparse
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import RTL_LETTERS, TEMPLATES, find_browser, load_brand, next_version_dir  # noqa: E402


def slide_html(s, brand):
    def e(text):
        """On a right-to-left page, text without a right-to-left letter (@name, English) keeps its own order."""
        flip = brand.get("direction") == "rtl" and text and not RTL_LETTERS.search(text)
        return f"<bdi dir='ltr'>{html.escape(text)}</bdi>" if flip else html.escape(text)

    k = s.get("kind", "body")
    if k == "cover":
        inner = (f"<div class='kicker'>{e(s.get('kicker',''))}</div><h1>{e(s['title'])}</h1>"
                 f"<div class='note'>{e(s.get('note',''))}</div>")
    elif k == "list":
        inner = f"<h2>{e(s['title'])}</h2><ul>" + "".join(f"<li>{e(i)}</li>" for i in s.get("items", [])) + "</ul>"
    elif k == "quote":
        inner = f"<h2>{e(s['title'])}</h2><p>{e(s.get('body',''))}</p>"
    elif k == "cta":
        inner = f"<h2>{e(s['title'])}</h2><div class='handle'>{e(brand.get('handle',''))}</div>"
    else:
        inner = f"<h2>{e(s['title'])}</h2><p>{e(s.get('body',''))}</p>"
    return f"<div class='slide {k}'>{inner}</div>"


def fill(tpl, brand, content, progress):
    c, f, car = brand["colors"], brand.get("fonts", {}), brand.get("carousel", {})
    vals = {**c, "heading": f.get("heading", "Sans"), "body": f.get("body", "Sans"),
            "width": car.get("width", 1080), "height": car.get("height", 1350),
            "lang": brand.get("language", "en"), "dir": brand.get("direction", "ltr"),
            "content": content, "progress": progress}
    for key, val in vals.items():
        tpl = tpl.replace("{{" + key + "}}", str(val))
    return tpl


def browser(exe, *args):
    profile = tempfile.mkdtemp()
    try:
        subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                        f"--user-data-dir={profile}", *args], capture_output=True, timeout=90)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def shoot_installed_browser(pages, W, H):
    """Chrome's headless window is a little shorter than asked, so shoot taller and crop to the slide."""
    exe = find_browser()
    if not exe or not shutil.which("ffmpeg"):
        return False
    for src, dst in pages:
        raw = dst.with_name(f"raw-{dst.name}")
        browser(exe, "--force-device-scale-factor=1", f"--window-size={W},{H + 300}", f"--screenshot={raw.resolve()}",
                src.resolve().as_uri())
        if not raw.is_file():
            return False
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", f"crop={W}:{H}:0:0", "-frames:v", "1", str(dst)])
        raw.unlink()
        if not dst.is_file():
            return False
    return True


def make_pdf(pngs, pdf, W, H):
    try:
        from PIL import Image
        imgs = [Image.open(p).convert("RGB") for p in pngs]
        imgs[0].save(pdf, save_all=True, append_images=imgs[1:])
        return True
    except ImportError:
        pass
    exe = find_browser()
    if not exe:
        return False
    page = pdf.with_name("pdf-pages.html")
    page.write_text(f"<style>@page{{size:{W}px {H}px;margin:0}}body{{margin:0}}img{{display:block;width:{W}px;height:{H}px;"
                    "break-after:page}img:last-child{break-after:auto}</style>"
                    + "".join(f"<img src='{p.name}'>" for p in pngs), encoding="utf-8")
    browser(exe, "--no-pdf-header-footer", f"--print-to-pdf={pdf.resolve()}", page.resolve().as_uri())
    page.unlink()
    return pdf.is_file()


def shoot(pages, W, H):
    if shoot_installed_browser(pages, W, H):
        return True
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": W, "height": H})
            for src, dst in pages:
                pg.goto(Path(src).resolve().as_uri())
                pg.wait_for_timeout(150)
                pg.screenshot(path=str(dst))
            b.close()
        return True
    except ImportError:
        pass
    if shutil.which("node"):
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});"
              f"for(const [s,d] of {json.dumps([[Path(s).resolve().as_uri(), str(d)] for s, d in pages])})"
              "{await p.goto(s);await p.waitForTimeout(150);await p.screenshot({path:d});}await b.close();})()"
              ".catch(e=>{console.error(e.message);process.exit(1)});")
        f = Path(tempfile.mkdtemp()) / "shoot.js"
        f.write_text(js)
        r = subprocess.run(["node", str(f)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 0:
            return True
        print(f"node playwright failed: {r.stderr[-300:]}", file=sys.stderr)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slides")
    ap.add_argument("outdir")
    ap.add_argument("--brand")
    ap.add_argument("--template")
    a = ap.parse_args()
    brand = load_brand(explicit=a.brand)
    slides = json.loads(Path(a.slides).read_text(encoding="utf-8"))["slides"]
    own = Path(a.slides).resolve().parent / "slide.html"
    tpl = Path(a.template or (own if own.is_file() else TEMPLATES / "carousel" / "slide.html")).read_text(encoding="utf-8")
    out = next_version_dir(a.outdir, "carousel-v")
    car = brand.get("carousel", {})
    W, H = car.get("width", 1080), car.get("height", 1350)
    pages = []
    for i, s in enumerate(slides, 1):
        body = slide_html(s, brand)
        bar = f"<div class='bar'><i></i></div><div class='foot'>{i}/{len(slides)}</div>" if s.get("kind") != "cover" else ""
        page = fill(tpl, brand, body + bar, int(100 * i / len(slides)))
        hp = out / f"slide-{i:02d}.html"
        hp.write_text(page, encoding="utf-8")
        pages.append((hp, out / f"slide-{i:02d}.png"))
    if not shoot(pages, W, H):
        print(f"HTML written to {out}. To export PNGs, install Chrome or Edge, or: pip install playwright && playwright install chromium")
        return 2
    if not make_pdf([d for _, d in pages], out / "carousel.pdf", W, H):
        print("PNGs only: the PDF needs Chrome, Edge or pillow (pip install pillow)")
    print(f"{out}: {len(pages)} slides")
    return 0


if __name__ == "__main__":
    sys.exit(main())
