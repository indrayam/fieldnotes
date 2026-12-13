"""The public Field Notes catalog, shared by site_index.py (homepage, 404, sitemap)
and headmeta.py (each explainer's description and share tags)."""
# PUBLIC allowlist only. Newest first. (slug,title,date ISO,topic,summary)
DOCS=[
("pstack","pstack","2026-10-21","AI tooling","Lauren Tan’s pack of agent skills for Cursor: one router, /poteto-mode, picks a playbook and pulls in skills and principles as needed."),
("diagram-design","Diagram Design","2026-10-20","AI tooling","An agent skill that draws diagrams as one self-contained HTML file with hand-placed inline SVG. 54 types, three shipped skin presets, and an interactive topology template."),
("illo","Illo","2026-10-20","AI tooling","Turns an idea into an editorial illustration, labelled explainer or transparent cutout, with pixels from an external image model."),
("drawio","Draw.io","2026-10-20","AI tooling","jgraph’s draw.io skill: one SKILL.md shared across six agent plugins, including Grok Build Desktop and TUI, backed by the draw.io MCP servers."),
("pretty-mermaid","Pretty Mermaid","2026-10-20","AI tooling","Renders Mermaid diagrams to themed SVG/PNG with the beautiful-mermaid package. No headless browser needed."),
("excalidraw","Excalidraw","2026-10-20","AI tooling","An MCP server plus skill: a live Excalidraw canvas, REST and WebSocket sync, and headless PNG/SVG export."),
]
# Separate homepage section (Sutra's steer): one doc per skill from github.com/mattpocock/skills.
MP=[
("mattpocock-grill-with-docs","mattpocock/grill-with-docs","2026-10-23","Matt Pocock skills","A relentless design interview that writes a glossary and ADRs as you go. Two lines that load grilling and domain-modeling."),
("mattpocock-wayfinder","mattpocock/wayfinder","2026-10-23","Matt Pocock skills","Plans work too big for one session as a map of decision tickets on your issue tracker, resolved one ticket per session."),
("mattpocock-to-spec-to-tickets","mattpocock/to-spec → to-tickets","2026-10-23","Matt Pocock skills","Turns a finished conversation into a published spec, then a graph of tracer-bullet tickets that implement-spec builds."),
("mattpocock-handoff","mattpocock/handoff","2026-10-23","Matt Pocock skills","Compacts a conversation into a temp-folder note a fresh agent can pick up, with suggested skills and links instead of copies."),
("mattpocock-setup-matt-pocock-skills","mattpocock/setup-matt-pocock-skills","2026-10-23","Matt Pocock skills","A one-time interview that tells the engineering skills where your tracker, triage labels and glossary live."),
]
# Design Skills: one builder per project. Order fixed: Impeccable, Hallmark, UI/UX Pro Max.
DS=[
("pbakaus-impeccable","pbakaus/impeccable","2026-10-24","Design Skills","One skill, 24 commands and a no-LLM detector for app UI: PRODUCT.md, DESIGN.md, audit, critique, polish, bolder, quieter, animate."),
("nutlope-hallmark","nutlope/hallmark","2026-10-24","Design Skills","A landing-page skill with 48 themes, a 16-rule Floor and sloplint, a linter that fails AI tells before you ship."),
("nextlevelbuilder-ui-ux-pro-max","nextlevelbuilder/ui-ux-pro-max","2026-10-24","Design Skills","A searchable design reference, not a builder: when to search it and when to hand off to Impeccable or Hallmark."),
]

def entry(slug):
    """(slug,title,date,topic,summary) for a published doc, or None."""
    return next((d for d in DOCS+MP+DS if d[0]==slug),None)
