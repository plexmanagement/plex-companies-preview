#!/usr/bin/env python3
"""Copies the brand-package logo files the site uses into assets/brand/ (sources are never modified).
Run: python3 src/brand_assets.py   (then python3 src/build_pages.py)"""
import re, shutil, io
from pathlib import Path
from PIL import Image
SITE = Path(__file__).resolve().parents[1]
ROOT = Path('/workspace/plex-logo-family')
KIT, HKIT, PKG = ROOT / 'final-black', ROOT / 'hospitality-kit', ROOT / 'brand-package'
OUT = SITE / 'assets' / 'brand'; OUT.mkdir(parents=True, exist_ok=True)
KEYS = ['plex-companies', 'plex-real-estate', 'plex-contracting', 'plex-development', 'plex-hospitality']
def src(key): return (HKIT if key == 'plex-hospitality' else KIT) / key
# reversed horizontal logos (header, footer, family strip) incl. Property Management for the family strip
for key in KEYS + ['plex-property-management']:
    shutil.copyfile(src(key) / 'reversed' / f'{key}-horizontal.svg', OUT / f'{key}-horizontal-reversed.svg')
# favicons: obsidian plate + reversed mark (SVG), plus 32px and 180px PNG touch icons from the kit
for key in KEYS + ['plex-property-management']:
    m = (src(key) / 'reversed' / f'{key}-mark.svg').read_text()
    tag = re.match(r'<svg[^>]*>', m).group(0); vb = re.search(r'viewBox="([^"]+)"', tag).group(1)
    inner = re.sub(r'<title>.*?</title>', '', m[len(tag):])
    (OUT / f'{key}-favicon.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><rect width="64" height="64" rx="14" fill="#0A0A0B"/>'
        f'<svg x="6" y="8" width="52" height="48" viewBox="{vb}">{inner}</svg>')
    for n in (32, 180):
        shutil.copyfile(src(key) / 'mark' / f'{key}-favicon-{n}.png', OUT / f'{key}-favicon-{n}.png')
# marks used inline (flywheel hub, guarantee seal)
shutil.copyfile(KIT / 'plex-companies' / 'reversed' / 'plex-companies-mark.svg', OUT / 'plex-companies-mark-reversed.svg')
shutil.copyfile(KIT / 'plex-companies' / 'one-color-black' / 'plex-companies-mark.svg', OUT / 'plex-companies-mark-black.svg')
# Open Graph / social share images (1200x630, brand-package cover style; see brand-package-src/og.py)
for key in KEYS[:4] + ['plex-property-management', 'plex-hospitality']:
    im = Image.open(PKG / key / 'social' / f'{key}-og-1200x630.png').convert('RGB')
    im.save(OUT / f'{key}-og.jpg', quality=90, optimize=True, progressive=True)
# venue logos: real files, resized only (never redrawn); transparent margin trimmed
V = PKG / 'plex-hospitality' / 'venue-logos'
for name, f, w in [('varsity-ice-house', V / 'varsity-ice-house' / 'varsity-official.png', 720),
                   ('the-loft-bar', V / 'the-loft-bar' / 'loft-official.png', 720),
                   ('deeks-pizza', V / 'deeks-pizza' / 'DeeksSquareGreenOrange.png', 640)]:
    im = Image.open(f).convert('RGBA'); im = im.crop(im.getbbox())
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / 'venues' / f'{name}.png', optimize=True); print(name, im.size)
print('brand assets ok')
