#!/usr/bin/env python3
"""Check internal links and image sources in site/."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1] / 'site'
HREF = re.compile(r'(?:href|src)="([^"]*)"')
SRCSET = re.compile(r'srcset="([^"]*)"')
SKIP_PREFIX = ('mailto:', 'tel:', 'data:', 'javascript:')


def pages():
    return list(ROOT.rglob('*.html'))


def resolve(page: Path, url: str):
    url = url.strip()
    if not url or url.startswith('#') or url.startswith(SKIP_PREFIX):
        return None
    if url.startswith(('http://', 'https://')):
        return ('external', url)
    path, frag = (url.split('#', 1) + [''])[:2]
    frag = frag
    if path == '' or path.endswith('/'):
        # directory index
        target = (page.parent / path / 'index.html').resolve()
    else:
        target = (page.parent / path).resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        return ('escape', url)
    return ('file', target, frag)


def main():
    missing = []
    htmls = {p.resolve(): p.read_text(encoding='utf-8') for p in pages()}
    ids = {}
    id_re = re.compile(r'\bid="([^"]+)"')
    for path, text in htmls.items():
        ids[path] = set(id_re.findall(text))
    for path, text in htmls.items():
        urls = HREF.findall(text)
        for raw in SRCSET.findall(text):
            urls.extend(part.strip().split(' ')[0] for part in raw.split(',') if part.strip())
        for bit in urls:
            if not bit:
                continue
            got = resolve(path, bit)
            if not got or got[0] == 'external':
                continue
            if got[0] == 'escape':
                missing.append((path, bit, 'escapes site/'))
                continue
            target, frag = got[1], got[2]
            if not target.is_file():
                missing.append((path, bit, 'missing file'))
                continue
            if frag and target in ids and frag not in ids[target]:
                missing.append((path, bit, f'missing #{frag}'))
    if missing:
        for page, url, why in missing:
            print(f'{page.relative_to(ROOT)} -> {url} ({why})')
        print(f'{len(missing)} broken')
        return 1
    print(f'ok {len(htmls)} pages')
    return 0


if __name__ == '__main__':
    sys.exit(main())
