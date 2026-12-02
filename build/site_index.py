"""Build fieldnotes.indrayam.com home: 4th sibling of indrayam.com / dailydiff / resume.
Styled by build/style.css (shipped as /style.css); header.html holds the site nav."""
import sys,html,shutil,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from config import SITE, ASSETS, BUILD
site=sys.argv[1] if len(sys.argv)>1 else SITE
IMG=os.path.join(ASSETS,'images')
from catalog import DOCS, MP, DS  # PUBLIC allowlist only; see catalog.py
BLOCK={'ai-native-assessment','ai-harness-setup'}
assert not BLOCK & {d[0] for d in DOCS+MP+DS}
import datetime
def fmt(d): return datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
DOCS.sort(key=lambda d:d[2],reverse=True)
shutil.copy(os.path.join(BUILD,'style.css'),site+'/style.css')
# The icon shared by every indrayam.com site, served from the site root.
for f in ('favicon.ico','apple-touch-icon.png'): shutil.copy(f'{IMG}/{f}',site+'/'+f)
E=html.escape
HEADER=open(os.path.join(BUILD,'header.html')).read()
def li(s,t,d,tp,sm): return f'''<li class="doc-entry"><h3 class="doc-title"><a href="/{s}/">{E(t)}</a></h3>
<p class="doc-meta"><time datetime="{d}">{fmt(d)}</time></p><p class="doc-summary">{E(sm)}</p></li>'''
POTETO=[d for d in DOCS if d[0]=='pstack']
STORY=[d for d in DOCS if d[0]!='pstack']
poteto_items="\n".join(li(*d) for d in POTETO)
story_items="\n".join(li(*d) for d in STORY)
ds_items="\n".join(li(*d) for d in DS)
items="\n".join(f'''<li class="doc-entry"><h3 class="doc-title"><a href="/{s}/">{E(t)}</a></h3>
<p class="doc-meta"><time datetime="{d}">{fmt(d)}</time> &mdash; {E(tp)}</p><p class="doc-summary">{E(sm)}</p></li>''' for s,t,d,tp,sm in DOCS)
mp_items="\n".join(f'''<li class="doc-entry"><h3 class="doc-title"><a href="/{s}/">{E(t)}</a></h3>
<p class="doc-meta"><time datetime="{d}">{fmt(d)}</time></p><p class="doc-summary">{E(sm)}</p></li>''' for s,t,d,tp,sm in MP)
topics=sorted({d[3] for d in DOCS})
desc="Anand Sharma’s docs: long-form explainers on AI tooling, agent skills and whatever else I’m learning."
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Field Notes · Anand Sharma</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="https://fieldnotes.indrayam.com/">
<meta property="og:type" content="website"><meta property="og:title" content="Field Notes · Anand Sharma">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="https://fieldnotes.indrayam.com/">
<meta property="og:site_name" content="Field Notes · Anand Sharma">
<meta property="og:image" content="https://fieldnotes.indrayam.com/images/og-fieldnotes.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Field Notes: explainers on what I’m using and learning.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Field Notes · Anand Sharma">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="https://fieldnotes.indrayam.com/images/og-fieldnotes.png">
<meta name="theme-color" content="#e7651a">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300&amp;family=Lora:wght@400;700;900&amp;family=Newsreader:opsz,wght@6..72,400;6..72,700;6..72,900&amp;family=PT+Serif:wght@400;700&amp;family=Source+Sans+Pro:wght@400;700;900&amp;display=swap">
<link rel="stylesheet" href="/style.css">
</head>
<body>
{HEADER}

<main class="post archives-page">
<header class="page-masthead">
    <h1 class="page-masthead-name">Field Notes</h1>
</header>
<p class="docs-intro">Single-page explainers on things I’m using and learning: how they work, what they measure, where they fall short.</p>
<h2 id="poteto-skills">poteto Skills</h2>
<p class="docs-intro">Agent skills from Lauren Tan (poteto).</p>
<ul class="doc-list">
{poteto_items}
</ul>
<h2 id="matt-pocock-skills">Matt Pocock skills</h2>
<p class="docs-intro">One explainer per skill from <a href="https://github.com/mattpocock/skills">github.com/mattpocock/skills</a>, read at commit 5beb35b, with notes on pairing each with pstack.</p>
<ul class="doc-list">
{mp_items}
</ul>
<h2 id="storytelling-skills">Storytelling Skills</h2>
<p class="docs-intro">Skills for diagrams, illustrations and visual explanation.</p>
<ul class="doc-list">
{story_items}
</ul>
<h2 id="design-skills">Design Skills</h2>
<p class="docs-intro">Skills that build and review frontends. Pick one builder per project.</p>
<ul class="doc-list">
{ds_items}
</ul>
<p class="docs-topics">Topics: {", ".join(E(t) for t in ["poteto Skills","Matt Pocock skills","Storytelling Skills","Design Skills"])} &middot; {len(DOCS)+len(MP)+len(DS)} docs</p>
<p class="docs-companion">Field Notes are what I’ve studied up close. For things spotted in passing that may deserve a second look, see <a href="https://sightings.indrayam.com/">Sightings</a>.</p>
</main>
<p></p>
<footer class="copyright">
    <a href="https://creativecommons.org/licenses/by-nd-nc/1.0/">Copyright</a> &copy; 2026 Anand Sharma. <a href="https://blog.indrayam.com/disclaimer.html">Disclaimer</a>
</footer>
</body>
</html>
'''
open(site+'/index.html','w').write(page)

# 404 page: Vercel serves site/404.html for any missing path.
notfound=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 - Field Notes</title>
<meta name="description" content="No field notes on that page yet.">
<meta name="robots" content="noindex">
<meta property="og:type" content="website"><meta property="og:title" content="404 - Field Notes">
<meta property="og:description" content="No field notes on that page yet.">
<meta property="og:site_name" content="Field Notes · Anand Sharma">
<meta property="og:image" content="https://fieldnotes.indrayam.com/images/og-fieldnotes.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e7651a">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300&amp;family=Lora:wght@400;700;900&amp;family=Newsreader:opsz,wght@6..72,400;6..72,700;6..72,900&amp;family=PT+Serif:wght@400;700&amp;family=Source+Sans+Pro:wght@400;700;900&amp;display=swap">
<link rel="stylesheet" href="/style.css">
</head>
<body>
{HEADER}

<main class="post error-page">
<svg class="error-notebook" viewBox="0 0 200 200" width="160" height="160" role="img" aria-label="A blank notebook page">
<rect x="40" y="22" width="124" height="156" rx="6" fill="#fff" stroke="#e7651a" stroke-opacity="0.5" stroke-width="2"/>
<g stroke="#e7651a" stroke-opacity="0.22" stroke-width="2"><path d="M58 60H148M58 82H148M58 104H148M58 126H148M58 148H148"/></g>
<path d="M70 22V178" stroke="#b42318" stroke-opacity="0.35" stroke-width="2"/>
<g fill="#fff" stroke="#808080" stroke-width="2"><circle cx="40" cy="48" r="7"/><circle cx="40" cy="100" r="7"/><circle cx="40" cy="152" r="7"/></g>
</svg>
<p class="error-code-label">404</p>
<h1 class="page-masthead-name">Blank page</h1>
<p class="error-tagline">There are no field notes here yet. The explainer may have moved, or the link has a typo.</p>
<p class="error-back"><a href="/">&larr; All field notes</a></p>
</main>
<p></p>
<footer class="copyright">
    <a href="https://creativecommons.org/licenses/by-nd-nc/1.0/">Copyright</a> &copy; 2026 Anand Sharma. <a href="https://blog.indrayam.com/disclaimer.html">Disclaimer</a>
</footer>
</body>
</html>
'''
open(site+'/404.html','w').write(notfound)

# Sitemap: the homepage only. Explainers carry <meta name="robots" content="noindex,nofollow">
# (build/shell.py), and a sitemap should list only pages meant for search results.
newest=max(d[2] for d in DOCS+MP+DS)
open(site+'/sitemap.xml','w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://fieldnotes.indrayam.com/</loc><lastmod>{newest}</lastmod></url>
</urlset>
''')
