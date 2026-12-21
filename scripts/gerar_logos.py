#!/usr/bin/env python3
"""Gera os lockups do eLab (selo + wordmark "eLab / USP") em SVG com o texto convertido em curvas,
e opcionalmente em PNG de alta resolução.

O desenho reproduz o lockup do guia (references/logo-grafismos.md, seção 5.2): selo com 1,05em,
espaço de .28em, "eLab" em Montserrat 800 com letter-spacing -.04em e "USP" em Montserrat 400 a 27%,
com letter-spacing .02em. As posições foram medidas no Chrome com font-size 1000px, então
1 unidade do SVG = 1 px desse lockup. Margem em volta = área de proteção (metade do diâmetro do círculo).

Uso:
  python scripts/gerar_logos.py caminho/para/Montserrat-variavel.(ttf|woff2) [--png 3000]

A fonte precisa ser a Montserrat variável (eixo wght), como a do Google Fonts. Ela não fica no
repositório: só as curvas geradas a partir dela (licença OFL).
"""
import argparse
import pathlib
import shutil
import subprocess
import sys
import tempfile

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "skills/elab-marca/assets/logo"

INK, PAPER, VOLT = "#141313", "#F1F1F1", "#C6FF34"

# fundo, círculo, traço da lâmpada, "eLab", "USP"
VARIANTS = {
    "elab-logo-tinta-sobre-papel": (PAPER, INK, PAPER, INK, INK),   # preto com fundo branco
    "elab-logo-papel-sobre-tinta": (INK, PAPER, INK, PAPER, PAPER), # branco com fundo preto
    "elab-logo-tinta-sobre-volt": (VOLT, INK, VOLT, INK, INK),      # preto com fundo Volt
}

# Medidas do lockup com font-size 1000px (Chrome)
SYMBOL = 1050             # lado do selo (1,05em)
WM_X, WM_BASE = 1330, 883  # início e linha de base de "eLab"
US_X, US_BASE = 1346.1875, 1183  # início e linha de base de "USP"
US_SCALE = 0.27
KERN_LA = 6.90625          # kerning L-a da Montserrat 800, aplicado pelo navegador

BULB = """<g fill="none" stroke="{c}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="216,127 347,80 478,126 524,265 414,496 276,496 166,265"/>
      <path d="M216 127 L524 265 M166 265 H524 M216 127 L276 496 M166 265 L414 496"/>
      <path d="M271 540 H416 M271 576 H416 M271 611 H416"/>
    </g>"""


def text_paths(font, text, x0, base, scale, spacing, kern=None):
    """Curvas do texto + caixa (xmin, ymin, xmax, ymax) em coordenadas do SVG."""
    cmap, hmtx, gs = font.getBestCmap(), font["hmtx"], font.getGlyphSet()
    x, ds, box = x0, [], [1e9, 1e9, -1e9, -1e9]
    for i, ch in enumerate(text):
        name = cmap[ord(ch)]
        t = (scale, 0, 0, -scale, x, base)
        sp = SVGPathPen(gs)
        gs[name].draw(TransformPen(sp, t))
        ds.append(sp.getCommands())
        bp = BoundsPen(gs)
        gs[name].draw(TransformPen(bp, t))
        if bp.bounds:
            a, b, c, d = bp.bounds
            box = [min(box[0], a), min(box[1], b), max(box[2], c), max(box[3], d)]
        x += hmtx[name][0] * scale + spacing
        if kern and i + 1 < len(text):
            x += kern.get(ch + text[i + 1], 0)
    return " ".join(ds), box


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def build(font_path):
    f800 = instantiateVariableFont(TTFont(font_path), {"wght": 800})
    f400 = instantiateVariableFont(TTFont(font_path), {"wght": 400})
    wm, wbox = text_paths(f800, "eLab", WM_X, WM_BASE, 1, -40, {"La": KERN_LA})
    us, ubox = text_paths(f400, "USP", US_X, US_BASE, US_SCALE, 0.02 * 1000 * US_SCALE)

    k = SYMBOL / 690
    cx = cy = 345 * k
    r = 330 * k
    xmin, ymin = cx - r, min(cy - r, wbox[1])
    xmax, ymax = max(wbox[2], ubox[2]), max(cy + r, ubox[3])
    pad = r  # área de proteção: metade do diâmetro
    vx, vy, vw, vh = xmin - pad, ymin - pad, xmax - xmin + 2 * pad, ymax - ymin + 2 * pad

    files = []
    for name, (bg, circ, stroke, cwm, cus) in VARIANTS.items():
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fmt(vx)} {fmt(vy)} {fmt(vw)} {fmt(vh)}" role="img" aria-label="eLab USP">
  <title>eLab USP</title>
  <rect x="{fmt(vx)}" y="{fmt(vy)}" width="{fmt(vw)}" height="{fmt(vh)}" fill="{bg}"/>
  <circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(r)}" fill="{circ}"/>
  <g transform="scale({fmt(k)})">
    {BULB.format(c=stroke)}
  </g>
  <path fill="{cwm}" d="{wm}"/>
  <path fill="{cus}" d="{us}"/>
</svg>
"""
        p = OUT / f"{name}.svg"
        p.write_text(svg, encoding="utf-8")
        files.append((p, bg))
        print(f"{p.relative_to(ROOT)}  ({len(svg)} bytes)")
    return files, vw / vh


def find_chrome():
    for c in ("chrome", "google-chrome", "chromium", "msedge",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        p = shutil.which(c) or (c if pathlib.Path(c).exists() else None)
        if p:
            return p
    return None


def to_png(files, ratio, width):
    chrome = find_chrome()
    if not chrome:
        sys.exit("Chrome/Edge não encontrado: os SVGs foram gerados, os PNGs não.")
    height = round(width / ratio)
    (OUT / "png").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for svg, bg in files:
            html = pathlib.Path(tmp) / "p.html"
            html.write_text(f'<html><body style="margin:0;background:{bg}"><img src="{svg.as_uri()}" '
                            f'style="display:block;width:{width}px;height:{height}px"></body></html>',
                            encoding="utf-8")
            png = OUT / "png" / f"{svg.stem}.png"
            subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars",
                            "--allow-file-access-from-files", f"--window-size={width},{height}",
                            f"--screenshot={png}", html.as_uri()],
                           check=True, capture_output=True)
            print(f"{png.relative_to(ROOT)}  ({width}x{height})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("fonte")
    ap.add_argument("--png", type=int, metavar="LARGURA", help="também exporta PNG com essa largura")
    a = ap.parse_args()
    files, ratio = build(a.fonte)
    if a.png:
        to_png(files, ratio, a.png)
