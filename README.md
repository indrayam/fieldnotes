# fieldnotes.indrayam.com

Single-page explainers, each a self-contained HTML file. Edited from more than one machine and agent, so follow the sync rules in `AGENTS.md`.

## Layout
- `site/`: exactly what is deployed. One folder per doc (`site/<slug>/index.html`) plus the home page `site/index.html`. Gallery images live beside their page in `site/<slug>/img/`: `build.py` runs `build/imgout.py` after each doc to move inline base64 images into content-hashed files there.
- `build/`: generators. `build.py` is the entry point, `config.py` holds all paths, `skdoc.py`/`shell.py`/`explorer.py`/`gal.py`/`base.css` are the shared template, `<slug>_data/doc.py` (and `pst.py` + `pstack_data/` for pstack; `mattpocock_data/<skill>.py` + `mattpocock_data/common.py` for the Matt Pocock skills; `design_data/<skill>.py` + `design_data/common.py` for the Design Skills) hold each doc's content, `catalog.py` lists the public docs (slug, title, date, summary), `site_index.py` builds the home page, `404.html` and `sitemap.xml` from it, `headmeta.py` adds each explainer's description and share-card tags from it (`build.py` runs it after every doc; run `python3 build/headmeta.py` to refresh pages without rebuilding them), `og-fieldnotes.html` is the source of the share image `site/images/og-fieldnotes.png` (re-render with headless Chrome at 1200x630, then `magick ... PNG8:`), `assets/` holds committed images and gallery data.

## Deploys
Push to `main` and Vercel (project `fieldnotes`, Root Directory `site`, no build step) deploys automatically. Nothing is built on Vercel; commit the generated `site/` files.

## Building
```
pip install -r build/requirements.txt     # Pillow
python3 build/build.py all                # or: pstack | diagram-design | illo | drawio | pretty-mermaid | excalidraw | mattpocock-<skill> | pbakaus-impeccable | nutlope-hallmark | nextlevelbuilder-ui-ux-pro-max | index
```
Each doc quotes its source repo and checks every quote at build time (build fails on a mismatch), so it needs that repo checked out at the commit named in the doc's footer. Point to them with env vars (defaults are the box paths):

| Var | Repo |
|---|---|
| `PSTACK_SRC` | github.com/cursor/plugins (contains `pstack/`, full history) |
| `DIAGRAM_DESIGN_SRC` | github.com/cathrynlavery/diagram-design @ 795eec4 |
| `ILLO_SRC` | github.com/tmchow/illo-skill @ 0b0abee |
| `DRAWIO_SRC` | github.com/jgraph/drawio-mcp @ b7941af |
| `PRETTY_MERMAID_SRC` | github.com/imxv/Pretty-mermaid-skills @ e234ab7 |
| `EXCALIDRAW_SRC` | github.com/yctimlin/mcp_excalidraw @ 4104b33 |
| `MATTPOCOCK_SKILLS_SRC` | github.com/mattpocock/skills @ 5beb35b (the five `mattpocock-*` docs) |
| `IMPECCABLE_SRC` | github.com/pbakaus/impeccable @ 9368675 (`pbakaus-impeccable`) |
| `HALLMARK_SRC` | github.com/nutlope/hallmark @ 7ec8682 (`nutlope-hallmark`) |
| `UIUXPROMAX_SRC` | github.com/nextlevelbuilder/ui-ux-pro-max-skill @ b7d5353 (`nextlevelbuilder-ui-ux-pro-max`) |

A missing source stops the build with a message naming the var. You only need the sources for the docs you rebuild.

## Rules
- Hand edits in `site/` are fine for pages that are not generated.
- Generated docs (everything listed above): edit `build/`, then rebuild. A hand edit to their `site/` file is overwritten on the next rebuild.
- Check branch and working-tree state before editing; follow `AGENTS.md` for safe synchronization. Keep commits small; never force-push.
- No internal Cisco material (ai-native-assessment, ai-harness-setup, anything from work). `build.py` fails if it finds it.
- Content work stays in this repo; don't edit the sibling indrayam.com repos from here. Shared site chrome (header nav, footer, favicon, and the matching rules in `build/style.css`) may change here as part of a cross-site update; see `AGENTS.md`. The homepage's stylesheet is `build/style.css`, copied to `site/style.css` on rebuild; it no longer comes from the blog.
