"""Write the public site into site/ and nothing else.

Logical page ids (index.html, real-estate.html, guides/....html) stay inside the
generators. This module maps them to division folders and rewrites relative URLs
for the folder depth. Source assets, styles, and scripts are copied in.
src/, BRAND notes, and the internal playbook are not copied.
"""
import os
import shutil
import site_config as SC

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'site')
WROTE = []  # (logical, held)


def out_rel(logical):
    if logical not in SC.ROUTES:
        raise SystemExit(f'no public route for {logical}')
    route = SC.ROUTES[logical]
    return 'index.html' if route == '' else route + 'index.html'


def depth_of(logical):
    return out_rel(logical).count('/')


def rebase_url(url, depth):
    if url.startswith(('http:', 'https:', 'mailto:', 'tel:', 'data:', '#', '//')):
        return url
    while url.startswith('../'):
        url = url[3:]
    frag = ''
    if '#' in url:
        url, frag = url.split('#', 1)
        frag = '#' + frag
    prefix = '../' * depth
    if url in SC.ROUTES:
        route = SC.ROUTES[url]
        if route == '':
            return (prefix or './') + frag
        return prefix + route + frag
    return prefix + url + frag


def rebase_srcset(value, depth):
    parts = []
    for part in value.split(','):
        part = part.strip()
        if not part:
            continue
        bits = part.split()
        bits[0] = rebase_url(bits[0], depth)
        parts.append(' '.join(bits))
    return ', '.join(parts)


def rebase(html, depth):
    import re
    def attr(m):
        name, val = m.group(1), m.group(2)
        if name == 'srcset':
            return f'{name}="{rebase_srcset(val, depth)}"'
        return f'{name}="{rebase_url(val, depth)}"'
    return re.sub(r'(href|src|srcset)="([^"]*)"', attr, html)


def write(logical, html, held=False):
    html = rebase(html, depth_of(logical))
    dest = os.path.join(OUT, out_rel(logical))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, 'w', encoding='utf-8') as f:
        f.write(html)
    WROTE.append((logical, held or logical in SC.HELD))


def _copy_assets():
    src = os.path.join(ROOT, 'assets')
    dst = os.path.join(OUT, 'assets')
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns('*.jpg'))
    # Social cards are jpg and must ship. Source hero jpgs stay in the repo only.
    brand_src = os.path.join(src, 'brand')
    brand_dst = os.path.join(dst, 'brand')
    os.makedirs(brand_dst, exist_ok=True)
    for name in os.listdir(brand_src):
        if name.endswith('.jpg'):
            shutil.copy2(os.path.join(brand_src, name), os.path.join(brand_dst, name))


def _robots():
    if not SC.ALLOW_INDEXING:
        body = (
            '# This build is not served on the SITE_BASE_URL host.\n'
            '# Disallow until ALLOW_INDEXING is true and the site is rebuilt for plexcompanies.com.\n'
            'User-agent: *\n'
            'Disallow: /\n'
        )
    else:
        body = (
            'User-agent: *\n'
            'Allow: /\n'
            'Disallow: /silent-partner-os/\n'
            f'Sitemap: {SC.origin()}/sitemap.xml\n'
        )
    with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write(body)


def _sitemap():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    seen = set()
    for logical, held in WROTE:
        if held or logical in SC.HELD or logical in seen:
            continue
        seen.add(logical)
        loc = SC.public_url(logical)
        lines.append(f'  <url><loc>{loc}</loc></url>')
    lines.append('</urlset>')
    with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


def finalize():
    os.makedirs(OUT, exist_ok=True)
    _copy_assets()
    for name in ('styles.css', 'leads.js', 'app.js', 'growth.js', 'spos.js', 'funnels.js'):
        shutil.copy2(os.path.join(ROOT, name), os.path.join(OUT, name))
    open(os.path.join(OUT, '.nojekyll'), 'w').close()
    # Custom domain for GitHub Pages. Actions deploys take the domain from
    # Settings -> Pages, but the published output names plexcompanies.com too.
    if SC.CUSTOM_DOMAIN:
        with open(os.path.join(OUT, 'CNAME'), 'w', encoding='utf-8') as f:
            f.write(SC.CUSTOM_DOMAIN + '\n')
    _robots()
    _sitemap()
    print(f'published {len(WROTE)} pages to site/')
