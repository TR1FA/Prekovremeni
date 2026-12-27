"""Crta ikonice aplikacije iz SVG-a: prsten sata, svetli luk = prekovremeni sati.

  python tools/make_icons.py      (treba playwright i Edge)
"""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parent.parent / "icons"
C, R, W = 512, 292, 92          # centar, poluprecnik i debljina prstena (platno 1024)


def pt(deg, r=R):
    a = math.radians(deg)
    return f"{C + r * math.sin(a):.1f} {C - r * math.cos(a):.1f}"


def arc(a, b):
    return f"M{pt(a)} A{R} {R} 0 {int(b - a > 180)} 1 {pt(b)}"


def svg(radius, scale):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="100%" height="100%">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f63e0"/><stop offset=".5" stop-color="#1450b8"/><stop offset="1" stop-color="#071a45"/></linearGradient>
  <radialGradient id="hi" cx=".22" cy=".08" r=".8"><stop offset="0" stop-color="#8cc4ff" stop-opacity=".3"/><stop offset="1" stop-color="#8cc4ff" stop-opacity="0"/></radialGradient>
  <linearGradient id="ot" x1="0" y1="1" x2=".6" y2="0"><stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#7ff5e1"/></linearGradient>
  <filter id="gl" filterUnits="userSpaceOnUse" x="0" y="0" width="1024" height="1024"><feGaussianBlur stdDeviation="30"/></filter>
</defs>
<g><rect width="1024" height="1024" rx="{radius}" fill="url(#bg)"/><rect width="1024" height="1024" rx="{radius}" fill="url(#hi)"/></g>
<g transform="translate(512 512) scale({scale}) translate(-512 -512)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="{arc(0, 238)}" stroke="#fff" stroke-width="{W}"/>
  <path d="{arc(270, 328)}" stroke="#22d3ee" stroke-width="{W}" opacity=".6" filter="url(#gl)"/>
  <path d="{arc(270, 328)}" stroke="url(#ot)" stroke-width="{W}"/>
  <path d="M512 372 V520 L604 584" stroke="#fff" stroke-width="72"/>
</g></svg>"""


def main():
    jobs = [("icon-192.png", 230, 1, 192), ("icon-512.png", 230, 1, 512),
            ("apple-touch-icon.png", 0, 1, 180),          # iOS sam zaobljuje
            ("icon-maskable-512.png", 0, .84, 512),       # Android: sadrzaj u sigurnoj zoni
            ("favicon.png", 230, 1.12, 64)]
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        for name, radius, scale, size in jobs:
            pg = b.new_page(viewport={"width": size, "height": size})
            pg.set_content(f"<style>*{{margin:0}}svg{{display:block}}</style>{svg(radius, scale)}")
            pg.screenshot(path=OUT / name, omit_background=True)
            pg.close()
            print("ok", name)
        b.close()


if __name__ == "__main__":
    main()
