"""Description and share-card tags for each explainer's <head>.

build.py runs apply(slug) after building a doc. The tags sit between marker
comments, so re-running replaces them instead of adding a second copy. Run this
file directly to update every built explainer without rebuilding it (rebuilding
needs the upstream source checkouts):  python3 build/headmeta.py [slug ...]
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import SITE
from catalog import entry, DOCS, MP, DS

BASE = 'https://fieldnotes.indrayam.com'
IMAGE = BASE + '/images/og-fieldnotes.png'
IMAGE_ALT = 'Field Notes: explainers on what I’m using and learning.'
START, END = '<!-- headmeta -->', '<!-- /headmeta -->'
BLOCK = re.compile(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', re.S)


def tags(slug, title, summary):
    E = lambda s: html.escape(s, quote=True)
    url = f'{BASE}/{slug}/'
    return '\n'.join([
        START,
        f'<meta name="description" content="{E(summary)}">',
        '<meta property="og:type" content="article">',
        f'<meta property="og:title" content="{E(title)}">',
        f'<meta property="og:description" content="{E(summary)}">',
        f'<meta property="og:url" content="{url}">',
        '<meta property="og:site_name" content="Field Notes · Anand Sharma">',
        f'<meta property="og:image" content="{IMAGE}">',
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{E(IMAGE_ALT)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{E(title)}">',
        f'<meta name="twitter:description" content="{E(summary)}">',
        f'<meta name="twitter:image" content="{IMAGE}">',
        '<meta name="theme-color" content="#e7651a">',
        END,
    ]) + '\n'


def apply(slug):
    d = entry(slug)
    if not d:
        return False  # not in the public catalog: leave the page alone
    path = os.path.join(SITE, slug, 'index.html')
    s = open(path, encoding='utf-8').read()
    s = BLOCK.sub('', s)
    m = re.search(r'<title>(.*?)</title>\n?', s, re.S)
    if not m:
        sys.exit(f'{slug}: no <title> to anchor the head tags')
    title = html.unescape(m.group(1)).strip()
    s = s[:m.end()] + ('' if m.group(0).endswith('\n') else '\n') + tags(slug, title, d[4]) + s[m.end():]
    open(path, 'w', encoding='utf-8').write(s)
    return True


if __name__ == '__main__':
    slugs = sys.argv[1:] or [d[0] for d in DOCS + MP + DS]
    for slug in slugs:
        print(('updated ' if apply(slug) else 'skipped ') + slug)
