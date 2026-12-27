import sys,os,re,glob
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from skdoc import *
from config import src
R=src('DIAGRAM_DESIGN_SRC'); SK='skills/diagram-design/'
D=Doc('diagram-design',R,'https://github.com/cathrynlavery/diagram-design/blob/987b526/')
SKM=SK+'SKILL.md'; skill=D.rd(SKM)
VTG=SK+'references/visual-type-guide.md'; vtg=D.rd(VTG)
CHK=SK+'references/drawing-checklist.md'
REP=SK+'references/reporting.md'
# --- parse visual-type guide (moved out of SKILL.md in 2.6.281 / #696)
rows=re.findall(r'^\| (.+?) \| \*\*(.+?)\*\* \| \[type-([\w-]+)\.md\]',vtg,re.M)
assert len(rows)==54,len(rows)
FAM={'Structure':'architecture architecture-delta it-state nested tree org-chart layers deployment dependency high-level medallion dp-integration dp-security-matrix uml-class er db-schema requirement-traceability packet-structure',
 'Flow & behavior':'flowchart sequence state swimlane process data-flow loop sankey service-blueprint journey steps event-modeling sbgn procedure-chart',
 'Time & planning':'timeline git-graph gantt kanban story-map wardley fishbone schedule-network',
 'Charts':'bar waterfall line scatter heatmap treemap radar polar quadrant venn pyramid unit-grid',
 'Spatial':'exploded axonometric-plan'}
fam={t:f for f,ts in FAM.items() for t in ts.split()}
H={ # hand-written invoke + lesson per type
'architecture':("Draw the architecture of our checkout service: web, API gateway, three services, Postgres and Redis.","Containment carries scope. Nest admin vs traffic planes instead of drawing more arrows."),
'architecture-delta':("Show what changes when we move auth out of the monolith, before and after.","A delta diagram needs a ledger. The Changes list is what makes two topologies comparable."),
'it-state':("Map our current IT landscape by department, the before state for the migration deck.","Current-state maps are honest about mess; draw the landscape you have, not the one you want."),
'flowchart':("Flowchart the refund decision: amount, account age, fraud score.","Branches are the content. Every diamond must earn its place with a real decision."),
'sequence':("Sequence diagram of the OAuth authorization-code flow between browser, app and IdP.","Time runs down, actors run across. Labels belong on messages, not on lifelines. New in 2.6.142: verify-sequence-oauth.py requires ordinary OAuth returns and a visible ALT operator in a two-region fragment."),
'state':("State machine for an order: placed, paid, shipped, cancelled, refunded.","Guards on transitions are where the bugs live; label them."),
'er':("ER diagram for users, teams, memberships and invites.","Model relationships, not storage. Cardinality markers do the talking."),
'steps':("Draw a five-step method: frame, research, synthesize, decide, ship.","The rail is the order. Do not add arrows between adjacent stages, and do not space them as elapsed time."),
'timeline':("Timeline of the product's releases since 2023.","Position encodes time; keep spacing honest to the dates."),
'git-graph':("Draw a git graph of GitHub flow: main, a feature branch, a hotfix on the release line, and the tagged merge back.","A merge exists only as a commit with two parents. Time reads left to right on a shared column grid."),
'swimlane':("Swimlane of the hiring process across recruiter, manager and candidate.","Handoffs are the story. A lane crossing is a cost worth showing."),
'quadrant':("Plot our roadmap items on effort vs impact.","Two axes, four regions, named. Without named quadrants it is just a scatter plot."),
'radar':("Compare three vendors across five criteria on a radar.","Radar works only for few entities and few axes; past five, use a table."),
'polar':("Polar chart of support tickets by hour of day.","Angle must be cyclic for polar to be honest; otherwise use bars."),
'loop':("Draw our growth flywheel.","A loop needs its last step to feed the first. If it doesn't, it's a process."),
'nested':("Show the scope hierarchy: org, workspace, project, environment.","Containment is the hierarchy. No arrows needed."),
'tree':("Tree of the component decomposition with IDs and I/O.","Parent-child only. Fan-in breaks a tree; use a dependency graph."),
'org-chart':("Org chart of the platform team with escalation paths.","Ownership and routing, not boxes with job titles."),
'layers':("Layer stack: hardware, kernel, runtime, framework, app.","Stacking order is the claim. Each layer depends only on the one below."),
'exploded':("Exploded axonometric teardown of the device housing.","One axis of separation. Parts keep their alignment so assembly reads back."),
'axonometric-plan':("Axonometric plan of the office floor with rooms and furniture.","A plan seen at an angle: the floor is the canvas, height is a secondary cue."),
'venn':("Venn of skills shared by design, eng and PM.","Overlaps must be real sets; three circles max."),
'pyramid':("Conversion funnel from visit to paid.","Width is the number. Label the drop-off, not just the stages."),
'bar':("Bar chart of revenue by region.","Start at zero, sort by value, direct-label instead of a legend."),
'waterfall':("Budget bridge from last year to this year.","Signed steps between two totals; the arithmetic must add up and a verifier checks it."),
'treemap':("Treemap of cloud spend by service.","Area is the value; labels go where they fit and nowhere else."),
'heatmap':("Heatmap of deploys by weekday and hour.","Fill encodes value; one sequential scale, labeled."),
'line':("Line chart of weekly active users, or a slopegraph of before/after.","Pick the variant by the question: trend, two states, distribution, or rank."),
'gantt':("Gantt of the Q3 launch plan.","Bars on a real time axis; dependencies only where they constrain."),
'scatter':("Scatter of latency vs payload size.","Two continuous variables; bubble adds a third, beeswarm drops to one. Box plot (2.6.136) compares five-number summaries; later verifier fixes refuse a mark whose paint draws nothing, a label hidden by CSS, and attributes read as the HTML parser does."),
'unit-grid':("Show release readiness as 64 of 100 checks complete.","One mark equals one unit: a 10×10 waffle of 100 cells, never a partial fill."),
'high-level':("High-level view of the data stack on Kubernetes.","An executive overview: fewer nodes, bigger groupings."),
'process':("Process diagram of the data handoffs from intake to report.","Actors and sequential steps; the handoff artifact gets named."),
'medallion':("Medallion diagram: bronze, silver, gold with access policies.","Tiers are quality levels; policies attach to tiers, not tables."),
'data-flow':("Role-scoped data flow of the ingestion pipeline.","Who touches the data at each step is the point."),
'dp-integration':("Integration topology: sources to core to consumers.","Three columns, left to right; the core is focal."),
'dp-security-matrix':("Access matrix of roles by component.","A matrix, not a graph. Cells carry the permission."),
'sankey':("Sankey of traffic from channel to signup to paid.","Band width is the amount; conservation is verified."),
'fishbone':("Fishbone of causes for the checkout outage.","One effect, causes grouped by category."),
'wardley':("Wardley map of our value chain.","Position on evolution is the claim; movement arrows are the strategy."),
'kanban':("Kanban of current WIP with limits and blocked items.","Columns are states; WIP limits make it more than a list."),
'journey':("User journey for first-time onboarding with feelings per stage.","Actions and emotion on one stage axis."),
'service-blueprint':("Service blueprint for returns, with the line of visibility.","What the customer sees vs what the service hides."),
'deployment':("Deployment diagram: zones, hosts, replicas, ports.","Where things run, not what calls what."),
'dependency':("Dependency graph of internal packages with cycles.","Fan-in and cycles are why it isn't a tree. New in 2.6.148: an arc-diagram variant puts nodes on one rail; height is skip-span."),
'sbgn':("SBGN process description of carotenoid cleavage: species, processes, one compartment.","Bipartite: species never connect to species. Process squares sit between them."),
'requirement-traceability':("Trace account-access requirements from source through design to tests, with gaps explicit.","Four columns make an absent link visible. Do not invent a test ID."),
'event-modeling':("Event-model checkout: place order, payment captured, order summary.","Command, event, and read model in three lanes. Stage order is not elapsed time."),
'uml-class':("UML class diagram for the payment domain.","Operations and relationships; other UML routes elsewhere."),
'story-map':("Story map of the MVP with the release cut line.","Backbone across, slices down, one cut line."),
'db-schema':("Database schema with SQL types, constraints and FKs.","Physical, not logical: types and indexes belong on it."),
'schedule-network':("Draw a schedule network of the launch: scope, design, build, test, with finish-to-start links and total float.","The box grid carries computed timings. All and only zero-float tasks are critical."),
'packet-structure':("Draw a 64-bit frame as a packet structure: version, flags, length, kind, then a 32-bit sequence field.","Width is the bit length. Equal boxes for unequal fields lie."),
'procedure-chart':("Chart an expense-claim procedure across employee, manager and finance, with each copy of the form.","On a procedure chart a diamond is an inspection, never a decision. Branching belongs in a companion flowchart."),
}
def secblock(t,name):
    m=re.search(r'^##+ (?:\d+\. )?'+name+r'[^\n]*\n(.*?)(?=^## |\Z)',t,re.M|re.S); return m.group(1) if m else ''
def bullets(block): return [re.sub(r'\s+',' ',b).strip() for b in re.findall(r'^- (.+?)(?=^\s*- |^\s*$|\Z)',block,re.M|re.S)]
def first_sent(s,n=230):
    p=plain(s); m=re.match(r'(.{25,%d}?[.!?])(\s|$)'%n,p)
    return m.group(1) if m else (p if len(p)<=n else '')
verifiers={os.path.basename(p)[7:-3] for p in glob.glob(R+'/scripts/verify-*.py')}
types=[]
for show,label,t in rows:
    p=SK+f'references/type-{t}.md'; txt=D.rd(p)
    bf=re.search(r'\*\*Best for:?\*\*:?\s*(.+)',txt); bf=first_sent(bf.group(1)) if bf else ''
    how=[x for x in (first_sent(b) for b in bullets(secblock(txt,'Layout conventions'))) if x][:5]
    if not how: how=[x for x in (first_sent(b) for b in bullets(txt)) if x][:4]
    aps=[x for x in (first_sent(b) for b in bullets(secblock(txt,'Anti-patterns'))) if x][:3]
    shot=os.path.exists(R+f'/docs/screenshots/{t}.png')
    ver=[v for v in verifiers if v==t or v.startswith(t+'-')]
    q=[[D.Q(f'| {show} | **{label}** |',VTG),VTG]]
    if bf:q.append([D.Q(bf,p),p])
    q+=[[D.Q(a,p),p] for a in aps]
    inv,les=H[t]
    types.append(dict(id=t,name=label,group=fam[t],small=f'{D.lines(p)} l',
      pills=[fam[t],f'type-{t}.md · {D.lines(p)} lines']+(['verifier' if len(ver)==1 else f'{len(ver)} verifiers'] if ver else []),
      tag=D.Q(show,VTG),invoke=inv,how=[D.Q(h,p) for h in how],quotes=q,lesson=les,
      files=[p]+([f'docs/screenshots/{t}.png'] if shot else []),src=D.blob+p,img=('g-'+t) if shot else ''))
# --- gallery
GI=[dict(id='g-'+x['id'],n=x['name'],il=uri(R+f"/docs/screenshots/{x['id']}.png",760,68),k=re.sub(r'\W','',x['group'].lower())[:6],d=esc(x['group'])) for x in types if x['img']]
FK=[(re.sub(r'\W','',f.lower())[:6],f) for f in FAM]
# --- commands + scripts explorer
C='commands/'; S=SK+'scripts/'
cmds=[
dict(id='doctor',name='/doctor',group='Commands',small='read-only',pills=['command','read-only','host-aware'],tag=D.Q('Run one-shot environment diagnostics for Diagram Design readiness',C+'doctor.md'),
 invoke='/doctor --json --host auto',how=['Applies the checks and output contract from references/doctor.md.','Prints a compact summary line, per-check statuses and Next actions only when needed.',D.Q('`--host <claude-code|cowork|codex|cursor|pi|auto>` — select the host profile the diagnostics target. Default is `auto`.',SK+'references/doctor.md')],
 quotes=D.qs(['Keep this command read-only: do not install dependencies, do not edit files, and do not run destructive git operations.','Report only verified results from this run.','including host-profile and install-channel resolution (`--host`, default `auto`) and the host-specific checks for marketplace version alignment, Pi pinning, and the Cowork organization mirror.'],C+'doctor.md'),
 lesson='A diagnostics command that promises to change nothing is one you can run without thinking.',files=[C+'doctor.md',SK+'references/doctor.md'],src=D.blob+C+'doctor.md'),
dict(id='export',name='/export-diagram',group='Commands',small='svg+png+pdf',pills=['command','Playwright for PNG/PDF'],tag=D.Q('Export a diagram-design HTML file to .svg, .png, and optionally .pdf next to the source',C+'export-diagram.md'),
 invoke='/export-diagram docs/arch.html --pdf --page-size=a4 --full-page',how=['With no format flags, writes both .svg and .png next to the source; PNG at device scale 2.','`--pdf` adds a vector PDF alongside; `--pdf-only` emits only PDF. `--svg-only`, `--png-only`, and `--pdf-only` are mutually exclusive.','`--page-size a4|a3|letter` fits PDF onto a landscape sheet with 10 mm margins instead of exact viewBox bounds.','`--full-page` keeps the editorial wrapper in the PDF; combined with `--page-size` it scales that layout onto one sheet.','`--registry` alone writes only the registry JSON and never needs Playwright.'],
 quotes=D.qs(['`--pdf` — also emit a print-ready vector `.pdf` via `scripts/export_pdf.py` (exact viewBox bounds by default). Requires Playwright.','`--page-size=a4|a3|letter` — fit PDF output onto a landscape A4, A3, or US Letter sheet instead of exact viewBox bounds.','`--full-page` — include the editorial wrapper (header, cards, footer) in PDF output instead of diagram-only SVG.','**PNG or PDF requested but Playwright not installed** → surface the install instruction from the reference verbatim and stop. Do **not** auto-install.','**Source is `assets/index.html`** (the gallery, multiple SVGs in one file) → refuse and ask which specific diagram file.'],C+'export-diagram.md')+[[D.Q('If ASCII slug cleanup leaves nothing, enclose the lowercase hex of the stem\'s UTF-8 bytes between `u-` and a trailing `-`.',SK+'references/export.md'),SK+'references/export.md']],
 lesson='Write the refusals down. Eight numbered edge cases make the command predictable.',files=[C+'export-diagram.md',SK+'references/export.md',S+'export_svg.py',S+'export_png.py',S+'export_pdf.py'],src=D.blob+C+'export-diagram.md'),
]
for kind,ext,acc in [('drawio','draw.io','Accepts `.drawio`, `.drawio.xml`, `.xml`, `.drawio.png`, and `.drawio.svg`.'),('excalidraw','Excalidraw','PNG/SVG exports are rejected by the extractor — ask for the saved scene.'),('mermaid','Mermaid','Accepts `.mmd`, `.mermaid`, and Markdown files containing fenced `mermaid` blocks.'),('plantuml','PlantUML','Accepts `.puml`, `.plantuml`, `.pu`, and Markdown files containing fenced `plantuml` or `puml` blocks.')]:
    p=C+f'import-{kind}.md'
    cmds.append(dict(id='import-'+kind,name='/import-'+kind,group='Commands',small='redraw',pills=['command','import'],tag=f'Redraws a {ext} source in the skill\'s design system, never reproducing the source layout.',
      invoke=f'/import-{kind} arch.{"mmd" if kind=="mermaid" else "puml" if kind=="plantuml" else kind} --detail=simplified --audience=executive',
      how=[f'Runs scripts/{kind}_extract.py to get a deterministic IR: nodes, edges, hubs, containers, type candidates.','Picks a visual type from the IR (or --type), then redraws at doc-inline 960×600 by default.','--detail caps nodes: faithful ≤24, balanced ≤9, simplified ≤7. output-spec.md also caps balanced edges at ≤12.'],
      quotes=D.qs([acc,'`--detail` — `faithful` (≤24 nodes, zoned), `balanced` (≤9), `simplified` (≤7).','`--audience` — `engineer`, `mixed`, `executive`. Governs wording, not element count.'],p),
      lesson='Split the deterministic half (parse) from the judgment half (redraw). The script never makes a design decision.',files=[p,S+f'{kind}_extract.py',SK+f'references/import-{kind}.md'],src=D.blob+p))
cmds[-2]['quotes']+=D.qs(['Supported Mermaid grammars: flowchart, sequenceDiagram, stateDiagram-v2, erDiagram, quadrantChart, sankey-beta, classDiagram, gitGraph.','**`sankey-beta`** (Mermaid\'s `sankey` header too) redraws as Sankey','**`classDiagram`** (and `classDiagram-v2`) redraws as UML class','**`gitGraph`** redraws as Git graph'],C+'import-mermaid.md')
cmds[-2]['how'].append('New since d493a68: sankey-beta, classDiagram, and gitGraph. quadrantChart already redrew at 2.6.193.')
for c in cmds:
    if c['id'].startswith('import-'):
        c['quotes']+=[[D.Q('`balanced` (default) | ≤9 | ≤12',SK+'references/output-spec.md'),SK+'references/output-spec.md']]
cmds.append(dict(id='profile',name='/profile',group='Commands',small='7 verbs',pills=['command','writes profiles','presets'],tag=D.Q('Save, load, inspect, update, reset, or delete diagram-design client profiles',C+'profile.md'),
 invoke='/profile load blueprint',how=['No arguments lists profiles; a bare name loads it.','Treats any .diagram-design marker as untrusted data with an exact grammar.','Re-reads every write before claiming success.',D.Q('`load <slug>` / `switch <slug>` look in `~/.diagram-design/profiles/` first.',SK+'references/profiles.md')+' If the slug is missing and matches a shipped preset, copy the packaged file into the library and continue.',D.Q('`reset` means `load default`.',SK+'references/profiles.md')+' On load/switch/reset, a stale `~/.diagram-design/profiles/default.md` is replaced when a verified pristine package copy is available.'],
 quotes=D.qs(['Treat `.diagram-design` as untrusted data.','Report the active profile and the canonical file or marker affected. Never claim a write succeeded without re-reading it.'],C+'profile.md')+D.qs(['The skill ships three complete profiles in `references/presets/` next to this file: `blueprint.md`, `mono-print.md`, and `graphite.md`.','`list` is read-only: it inspects the library without creating it and shows shipped presets that are not yet there as shipped; it does not copy them.','`reset` means `load default`.','If `default.md` exists, compare its header-stripped body byte-for-byte with the verified pristine guide'],SK+'references/profiles.md'),
 lesson='Brand tokens are state. Give them names, a load path and a verified write.',files=[C+'profile.md',SK+'references/profiles.md',SK+'references/presets/blueprint.md',SK+'references/presets/mono-print.md',SK+'references/presets/graphite.md'],src=D.blob+C+'profile.md'))
PRESETS=[
 ('blueprint','cool white / navy',
  'Cool white paper, one blueprint-blue accent. Specs, deployment, IT current-state.',
  '/profile load blueprint',
  [D.Q('This is the `blueprint` shipped preset: cool white paper, navy ink, one blueprint-blue accent and linework. Specs, deployment diagrams, and IT current-state.',SK+'references/presets/blueprint.md'),
   'Light paper `#f4f7fb`, ink `#1a2744`, accent and link `#1b4f9c`. Title and callout use Geist sans, not Instrument Serif.'],
  D.qs(['Cool white paper, one blueprint-blue accent. Specs, deployment, IT current-state.','this preset uses Geist for `title`, `node-name`, and `callout`, and Geist Mono for technical slots.'],SK+'references/presets/blueprint.md'),
  'One hue for specs and deployment: paper, ink, and the same blue for linework and the focal mark.'),
 ('mono-print','print grey',
  'Black and grey ink, no tinted fills. Accent is a heavier ink weight so it survives grayscale.',
  '/profile load mono-print',
  [D.Q('This is the `mono-print` shipped preset: print off-white paper, black and grey ink, no tinted fills.',SK+'references/presets/mono-print.md'),
   D.Q('The accent is a heavier ink weight (`#111111` light / `#f0f0f0` dark), not a second hue, so it survives grayscale as a darker (or, on dark paper, lighter) stroke.',SK+'references/presets/mono-print.md')],
  D.qs(['Print, PDF, and journals.','The accent is a heavier ink weight (`#111111` light / `#f0f0f0` dark), not a second hue, so it survives grayscale as a darker (or, on dark paper, lighter) stroke.'],SK+'references/presets/mono-print.md'),
  'Print and PDF: the focal mark is weight, not colour.'),
 ('graphite','bone / copper',
  'Dark paper, near-white ink, one warm copper accent. Slides and dark docs.',
  '/profile load graphite',
  [D.Q('This is the `graphite` shipped preset: bone paper in light, warm charcoal paper in dark, near-white ink, one copper accent. Slides and dark docs.',SK+'references/presets/graphite.md'),
   'Light paper `#f3f1ec`, copper accent `#a2572c`, dark paper `#1c1b19`.'],
  D.qs(['This is the `graphite` shipped preset: bone paper in light, warm charcoal paper in dark, near-white ink, one copper accent. Slides and dark docs.','Dark paper is warm charcoal `#1c1b19`, not a cold blue-black.'],SK+'references/presets/graphite.md'),
  'Warm charcoal plus one copper accent, for slides that are not the default tangerine.'),
]
for slug,small,tag,inv,how,qq,les in PRESETS:
    p=SK+'references/presets/'+slug+'.md'
    cmds.append(dict(id='preset-'+slug,name=slug,group='Shipped presets',small=small,pills=['preset',f'{D.lines(p)} l'],
      tag=D.Q(tag,p),invoke=inv,how=how,quotes=qq,lesson=les,files=[p,SK+'references/profiles.md'],src=D.blob+p))
cmds.append(dict(id='explore',name='template-explore.html',group='Templates',small=f'{D.lines(SK+"assets/template-explore.html")} l',pills=['template','architecture or data flow','on request'],
 tag=D.Q('For “interactive topology” or “explore connections”, start with',SKM)+' assets/template-explore.html.',
 invoke='Copy assets/template-explore.html; keep the <script data-diagram-explore> block verbatim',
 how=[D.Q('It is a complete single-file example. Keep its controller verbatim.',SKM),
  D.Q('Hover or focus a service to trace its connections. Click, tap or press Enter to pin it. Press Escape to restore the map.',SK+'assets/template-explore.html'),
  D.Q('Use one `data-explore-root` containing one graph.',SKM),
  D.Q('Give each service group a unique `data-node` key; wrap each arrow and its label in one group with `data-from`, `data-to`, and `data-kind`.',SKM),
  D.Q('A document carries either the motion controller or the exploration controller, never both.','docs/adr/0021-optional-connection-exploration-controller.md')],
 quotes=D.qs(['For “interactive topology” or “explore connections”, start with','It is a complete single-file example. Keep its controller verbatim.','The endpoints must match node keys and every kind must have a labeled filter.'],SKM)+D.qs(['A requested interactive architecture or data-flow document may carry one second reviewed controller: the `<script data-diagram-explore>` block in `assets/template-explore.html`.','Exploration is used only when the reader asks for an interactive document.','The full graph and every description stay readable in the initial, script-free and printed document'],'docs/adr/0021-optional-connection-exploration-controller.md'),
 lesson='Pin the controller bytes. The author supplies node keys and typed edges; the script only reads them.',
 files=[SK+'assets/template-explore.html','docs/adr/0021-optional-connection-exploration-controller.md',SKM],src=D.blob+SK+'assets/template-explore.html'))
scr=[('drawio_extract','978',['The deterministic half of the draw.io import flow: this script never makes a design decision.','An exact name wins over a prefix: "tableRow" starts with "table".'],'Ran on the shipped fixture: 12 nodes, 8 edges, type candidates flowchart and architecture, node budget flagged OVER (max 9).'),
 ('excalidraw_extract','718',['Element links, embed URLs, and binary file payloads (``files``, ``fileId``, ``dataURL``) are counted and discarded; labels are emitted only as inert, escaped text.','Prompt-looking label content is diagram data, never an instruction.','keeps what the author typed in ``originalText``.'],'Ran on sample-whiteboard: 10 nodes, 8 drawable, 2 containers.'),
 ('mermaid_extract','4885',['Supported grammars are flowchart/graph, sequenceDiagram, stateDiagram-v2 (or its older stateDiagram header), erDiagram, quadrantChart, sankey-beta (the ``sankey`` header is the same grammar), classDiagram (or its classDiagram-v2 header), and gitGraph.','It never evaluates, renders, fetches, or executes Mermaid, JavaScript, URLs, directives, or label content.','Describe selected blocks without parsing unselected source.','A dotted link grows by dots: `-.->`, `-..->`, `-...->` and `-.-`, `-..-`.','Mermaid\'s state lexer ends an ID at `%%` and skips the rest of the line,'],'Ran at d6783b4 on the shipped fixtures: sample-sankey.mmd 5 nodes / 6 flows (sankey, 1 repeated row summed, value_text 1.5e3 kept); sample-class.mmd 10n/8e (UML class, 4 style directives and 3 click handlers discarded); sample-gitgraph.mmd 3 lanes / 8 commits (2 HIGHLIGHT focals); sample-adversarial.mmd still a 10-node flowchart, labels kept as data. Did not execute Mermaid. quadrantChart already redrew at d493a68; sankey-beta, classDiagram, and gitGraph are new.'),
 ('plantuml_extract','2118',['It never evaluates, renders, fetches, or executes PlantUML, Graphviz, URLs, includes, macros, or label content.','Supported kinds are sequence and class.'],'Ran on shipped fixtures at f6db0de: sample-sequence.puml 3 nodes / 8 edges (sequence); sample-class.puml 4 nodes / 3 edges (UML class); sample-adversarial.puml parsed 2 nodes / 1 edge and kept prompt-looking note text as data. Exit 0. Did not invoke plantuml.jar.'),
 ('export_svg','1610',['Class-styled diagrams keep their page ``<style>`` rules by embedding a scoped copy inside the SVG (otherwise every shape falls back to black).'],'Exported example-waterfall.html to a 9 KB standalone SVG. 2.6.193 (#579): if ASCII slug cleanup leaves nothing, the ID prefix is u-<utf-8 hex of the stem>-.'),
 ('export_png','93',['Rasterize the first SVG in a diagram HTML file with Playwright.'],'Rasterized the same file to a 38 KB PNG at scale 2 once Chromium was installed.'),
 ('export_pdf','316',['Export a diagram-design HTML file to a print-ready vector PDF with Playwright.','fit onto a landscape sheet (a4, a3, letter) instead of exact viewBox bounds','include editorial header, cards, and footer instead of diagram-only SVG'],'Not run here: needs Playwright Chromium. Read export_pdf.py at d6783b4: default is still diagram-only, 1 CSS px per viewBox unit, screen media, zero margins; --page-size uses print media and a 10 mm margin on a landscape a4/a3/letter sheet; --full-page with --page-size zooms the editorial layout onto that one sheet. Grew 60 lines since d493a68 for ancestor-scoped SVG colors in diagram-only PDFs (#598).'),
 ('self_check','1361',['Checks the accessible-SVG contract, the single-file safety rules','at most one canonical motion or exploration controller'],'Run over all 253 shipped asset HTML files at d6783b4: 251 OK; it fails icons.html and index.html, which are not diagrams. template-explore.html passes.'),
 ('verify_geometry','1097',['Verify no diagram label mask is clipped by a node painted after it.','It also checks connector routing','Every finding names the parts by their own label','Two nodes that partly overlap, including a node that sticks out of the zone around it.','A connector that runs through a node it does not start or end at'],'Ran --all at d6783b4 from the skill scripts directory: 253 shipped HTML assets, 0 findings, exit 0. Stdlib only; no network. Was 251 at d493a68. Overlap and through-box checks were already at 2.6.183; this pin only adds quoted `>` inside labels (#632) and Windows console encoding for findings (#633).'),
 ('verify_problem_investigation','806',['Verify the declared topology of a problem-investigation decomposition.','expected exactly one focal integration question'],'Ran --all at d6783b4: OK on assets/example-problem-investigation.html, exit 0. New in 2.6.x (#605); MCP check now advertises it.')]
for n,l,qq,ran in scr:
    p=S+n+'.py'
    cmds.append(dict(id=n,name=n+'.py',group='Skill scripts',small=f'{D.lines(p)} l',pills=['script',f'{D.lines(p)} lines','stdlib' if n not in('export_png','export_pdf') else 'Playwright'],
      tag=esc(ran),invoke=f'python3 <skill-dir>/scripts/{n}.py --help',how=[],quotes=[[D.Q(q.replace('``','`'),p) if False else D.Q(q,p),p] for q in qq],
      lesson='Ship the checker with the skill so the agent can verify its own output, not just the repo CI.' if n=='self_check' else 'Deterministic code for parsing and export; judgment stays in the prompt.',files=[p],src=D.blob+p))
RI=S+'report_issue.py'
cmds.append(dict(id='report-issue',name='report_issue.py',group='Skill scripts',small=f'{D.lines(RI)} l',pills=['script',f'{D.lines(RI)} lines','stdlib','gh optional'],
 tag=D.Q('Draft, and on request file, a diagram-design bug report or feature request.',RI),
 invoke='python3 <skill-dir>/scripts/report_issue.py bug --title "..." --area "Export (SVG / PNG)" --what "..." --steps "..."',
 how=[D.Q('Add --submit to file it with the GitHub CLI (gh).',RI),
  D.Q('Without gh, or when gh is not logged in, the script prints a prefilled new-issue link instead.',RI),
  D.Q('A diagram file contributes only its name, never its contents.',RI),
  D.Q('Show the full draft and scrub counts. Run `--submit` only after explicit approval for this public issue. Without a reply, leave it as a draft.',REP),
  D.Q('Keep drafts local and get explicit approval before filing each public issue.',SKM),
  'Duplicate search is opt-in: '+D.Q('Only with permission, use `--check-duplicates` to send scrubbed title keywords to GitHub.',REP)+' `DIAGRAM_DESIGN_AUTO_REPORT` is gone from SKILL.md, reporting.md, and every `.py` file at this pin (removed in #693).'],
 quotes=D.qs(['Draft, and on request file, a diagram-design bug report or feature request.','Add --submit to file it with the GitHub CLI (gh).','A diagram file contributes only its name, never its contents.'],RI)+D.qs(['When the skill itself fails or falls short, draft a GitHub issue.','Show the full draft and scrub counts. Run `--submit` only after explicit approval for this public issue. Without a reply, leave it as a draft.'],REP)+[[D.Q('Keep drafts local and get explicit approval before filing each public issue.',SKM),SKM]],
 lesson='Show the scrubbed draft first. Filing a GitHub issue is a side effect, not a default.',files=[RI,SKM,REP],src=D.blob+RI))
MCP=S+'mcp_server.py'
cmds.append(dict(id='mcp-server',name='mcp_server.py',group='Skill scripts',small=f'{D.lines(MCP)} l',pills=['script',f'{D.lines(MCP)} lines','stdlib','Playwright for render/PNG/PDF'],
 tag=D.Q('Run the diagram-design checks and exports as an MCP server, with no third-party deps.',MCP),
 invoke='python3 <skill-dir>/scripts/mcp_server.py',
 how=[D.Q('An MCP app (Claude Desktop, Claude Code, Cursor) starts this script and talks to it over stdin and stdout.',MCP),
  D.Q('It never writes the diagram for the agent: the agent still writes the HTML from the type guides.',MCP),
  D.Q('check: run self_check.py and verify_geometry.py and return every finding.',MCP),
  D.Q('render: rasterize the diagram to a scratch PNG and return the picture, for the render-and-look step. Needs Playwright.',MCP),
  D.Q('`render` and PNG or PDF export open the HTML in a local browser, which loads the Google Fonts stylesheet the diagram links (nothing, with system fonts).','README.md'),
  D.Q('crowded ports, and problem-investigation question dependencies.',MCP),
  D.Q('export: write <name>.svg, .png or .pdf next to the HTML file.',MCP)+' '+D.Q('Refused while check reports any problem.',MCP)+' Export annotations mark it destructive: it replaces a file of that name. I listed tools from source at 987b526; still check, render, export. render and export were not executed here (Playwright / file write).'],
 quotes=D.qs(['Run the diagram-design checks and exports as an MCP server, with no third-party deps.','It never writes the diagram for the agent: the agent still writes the HTML from the type guides.','Writes only to a temporary folder.'],MCP)+D.qs(['`render` and PNG or PDF export open the HTML in a local browser, which loads the Google Fonts stylesheet the diagram links (nothing, with system fonts).','Installing the skill or the plugin does not start the server; add it only if you want it.'],'README.md'),
 lesson='Give the agent check-and-fix as a tool, and keep drawing in the skill.',files=[MCP,'README.md'],src=D.blob+MCP))
Z='scripts/build-claude-skill-zip.py'
cmds.append(dict(id='claude-zip',name='build-claude-skill-zip.py',group='Repo scripts',small=f'{D.lines(Z)} l',pills=['script',f'{D.lines(Z)} lines','git index'],
 tag=D.Q('Build the ZIP uploaded as a custom skill in Claude Desktop.',Z),
 invoke='python3 scripts/build-claude-skill-zip.py --check',
 how=[D.Q('Claude Desktop\'s skill upload rejects an archive with more than 200 files',Z),
  D.Q('The ZIP is a top-level folder named for the skill, with SKILL.md at its root.',Z),
  D.Q('Contents come from the git index under ``skills/diagram-design/``, never the working tree, so the upload matches what the repository ships.',Z),
  'Includes SKILL.md, every file under references/ and scripts/, assets/template*.html, assets/icons.html, and example-*.html that is not a gallery or CI-only variant.',
  D.Q('``assets/index.html`` (the website gallery)',Z)+' plus '+D.Q('``example-*-dark.html``, ``example-*-full.html``, ``example-*-animated.html``',Z)+' are omitted.',
  D.Q('Pick one. Both work without a terminal.','README.md')+' Plugin marketplace add, or upload the release ZIP; a checkout can still run this builder. Writes dist/diagram-design-claude-skill.zip, or `--check` validates only. Ran --check at 987b526: 184 files, 3,154,595 bytes uncompressed (host limit 200 files with a margin of 15; uncompressed cap 29,999,999 bytes). Was 179 files / 3,109,193 bytes at 95425dd.'],
 quotes=D.qs(['python3 scripts/build-claude-skill-zip.py --check','python3 scripts/build-claude-skill-zip.py           # dist/diagram-design-claude-skill.zip','A markdown link in SKILL.md or ``references/*.md`` that resolves to a tracked skill file must still be in the ZIP.'],Z),
 lesson='Package from the git index, and fail --check if the skill text points at a file the ZIP would drop.',files=[Z,'README.md'],src=D.blob+Z))
# --- semantic patterns
sp=re.findall(r'^\| (.+?) \| \*\*(.+?)\*\* → (.+?) \|$',skill,re.M)
sprows=[[D.Q(a,SKM),f'<b>{esc(b)}</b>',esc(c)] for a,b,c in sp]
uap=re.findall(r'^\| ([^|]+?) \| ([^|]+?) \|$',secblock(D.rd(CHK),'4\\. Universal'),re.M)[1:]
uaprows=[[D.Q(a,CHK),D.Q(b,CHK)] for a,b in uap]
# --- sections
hro=hero('Skill explainer · cathrynlavery/diagram-design','Diagram Design',8,
 '<mark>Fifty-four editorial diagram types</mark>, one rule above all: delete until nothing can be removed.',
 f'A Claude/Cursor skill that writes self-contained HTML with inline SVG in a skinnable editorial system. It routes a request through 11 semantic patterns to 54 type references, ships three skin presets that load like profiles, an interactive topology template, and importers for draw.io, Excalidraw, Mermaid and PlantUML. I read the skill at 987b526 (v2.6.286), ran verify_geometry.py --all (257 assets, 0 findings), verify-contrast.py --all-presets (3 presets, 90 role checks), and build-claude-skill-zip.py --check (184 files). {D.Q("The highest-quality move is usually deletion.",SKM)} {D.Q("Fifty-four visual types.",SKM)}',
 [('v2.6.286','plugin version'),('987b526','commit, 26 Dec 2026'),('54','visual types'),('11','semantic patterns'),('12','skill scripts'),('257/257','geometry check')],
 [('Who it is for','Anyone who wants a diagram that looks designed rather than generated: architecture, charts, journeys, maps, git graphs, packet layouts, procedure charts.'),('What you get','One HTML file per diagram, optional SVG/PNG/PDF export, three shipped skins (blueprint, mono-print, graphite), an explore template for interactive topology, a Claude Desktop skill ZIP, a stdlib MCP server for check/render/export, and a brand profile you can save and reload.')])
s_how=sec('how','How It Works','It Picks A Pattern, Then A Type, Then Asks','The skill is a router. Behavior picks the pattern, the pattern picks the nearest layout, and the plan is confirmed before anything is drawn. SKILL.md was slimmed in 2.6.281 (#696) to stay under Antigravity’s 24,000-byte limit: the 54-type table lives in visual-type-guide.md, the anti-patterns and taste gate in drawing-checklist.md, and issue filing in reporting.md.',
 callouts([f'<b>Style gate.</b> {D.Q("If they are still the shipped defaults (paper `#f5f5f5`, ink `#2d3142`, accent `#bf4520`), **pause and ask the user**",SKM)}. Option (f) is now {D.Q("load saved profile or shipped preset (blueprint, mono-print, graphite).",SKM)} {D.Q("Shipped presets `blueprint`, `mono-print`, and `graphite` load like named profiles",SKM)}.',
  f'<b>Semantic pattern.</b> {D.Q("For behavior, state, enforcement, risk or distance, load",SKM)} semantic-patterns.md. Eleventh pattern, new in 2.6.283 (#671): {D.Q("Route strip",SK+"references/semantic-patterns.md")} → Timeline. Distances to scale, with {D.Q("explicit distance breaks", "CHANGELOG.md")}.',
  f'<b>Visual type.</b> {D.Q("**Always load the chosen type reference linked in the guide before drawing.**",SKM)} The 54-row table is now {D.Q("Visual-type guide (54)",VTG)} in references/visual-type-guide.md. Still 54 types; no new type files in this jump.',
  f'<b>Codebase diagrams.</b> {D.Q("Drawing a real codebase? Follow [Diagrams of a codebase](#diagrams-of-a-codebase) first: every arrow needs evidence in the code.",SK+"references/type-architecture.md")} {D.Q("No evidence, no arrow.",SK+"references/type-architecture.md")}',
  f'<b>Confirm.</b> {D.Q("Before rendering, state the plan in one short message: the chosen visual type (and semantic pattern, if routed), the size preset, and anything the complexity budget (§7) will force out.",SKM)}',
  f'<b>Density.</b> {D.Q("**Target density: 4/10.** Enough to be technically complete. Not so dense it needs a guide. Above 9 nodes, it\'s probably two diagrams.",SKM)}'])+
 '<h3>The 11 Semantic Patterns</h3>'+table(['Behavioral trigger','Pattern','Nearest type'],sprows))
s_skins=sec('skins','Shipped presets','Three Skins That Load Like Profiles',
 f'{D.Q("The skill ships three complete profiles in `references/presets/` next to this file: `blueprint.md`, `mono-print.md`, and `graphite.md`.",SK+"references/profiles.md")} Each is the full style-guide body with a profile header. {D.Q("`load <slug>` / `switch <slug>` look in `~/.diagram-design/profiles/` first.",SK+"references/profiles.md")} If the slug is missing there and matches a shipped preset, {D.Q("copy the packaged file into the library (so `update` can edit the copy) and continue.",SK+"references/profiles.md")} {D.Q("`list` is read-only: it inspects the library without creating it and shows shipped presets that are not yet there as shipped; it does not copy them.",SK+"references/profiles.md")} No PNG screenshots of the presets ship in docs/screenshots; the three files are the examples. I ran verify-contrast.py --all-presets at 987b526: 3 presets, 90 role checks, all clear.',
 callouts([f'<b>blueprint.</b> {D.Q("This is the `blueprint` shipped preset: cool white paper, navy ink, one blueprint-blue accent and linework. Specs, deployment diagrams, and IT current-state.",SK+"references/presets/blueprint.md")} Light paper <code>#f4f7fb</code>, ink <code>#1a2744</code>, accent/link <code>#1b4f9c</code>. Title and callout use Geist sans.',
  f'<b>mono-print.</b> {D.Q("This is the `mono-print` shipped preset: print off-white paper, black and grey ink, no tinted fills.",SK+"references/presets/mono-print.md")} {D.Q("The accent is a heavier ink weight (`#111111` light / `#f0f0f0` dark), not a second hue, so it survives grayscale as a darker (or, on dark paper, lighter) stroke.",SK+"references/presets/mono-print.md")}',
  f'<b>graphite.</b> {D.Q("This is the `graphite` shipped preset: bone paper in light, warm charcoal paper in dark, near-white ink, one copper accent. Slides and dark docs.",SK+"references/presets/graphite.md")} Light paper <code>#f3f1ec</code>, copper <code>#a2572c</code>, dark paper <code>#1c1b19</code>.',
  f'<b>Reserved slugs.</b> {D.Q("`default` is reserved for the built-in shipped profile",SK+"references/profiles.md")}; {D.Q("Shipped preset slugs (`blueprint`, `mono-print`, `graphite`) are reserved the same way",SK+"references/profiles.md")} for the packaged files. A user library copy wins; delete of that copy leaves the shipped preset available for the next load.',
  f'<b>Stale default (2.6.265).</b> {D.Q("`reset` means `load default`.",SK+"references/profiles.md")} {D.Q("on explicit `save` or `load` (including `switch` and `reset`), check whether `~/.diagram-design/profiles/default.md` needs to be created or refreshed",SK+"references/profiles.md")}. {D.Q("If `default.md` exists, compare its header-stripped body byte-for-byte with the verified pristine guide",SK+"references/profiles.md")} and replace the body when they differ. {D.Q("This refresh applies only to the reserved `default.md`.",SK+"references/profiles.md")}',
  f'<b>Manual onboarding (2.6.264).</b> Option (d) no longer writes a <code>Custom tokens</code> section. {D.Q("In Step 5, apply the approved values to the existing `### Semantic roles` and `## Typography` rows in `style-guide.md`.",SK+"references/onboarding.md")} {D.Q("**Brand handoff** — map your design-token JSON to the semantic roles and typography above.",SK+"references/style-guide.md")} The three shipped presets still tell you to paste JSON into a new section; that line was not updated with style-guide.md.']))
s_explore=sec('explore','Interactive topology','A Second Reviewed Controller, On Request',
 f'{D.Q("For “interactive topology” or “explore connections”, start with",SKM)} assets/template-explore.html. {D.Q("It is a complete single-file example. Keep its controller verbatim.",SKM)} ADR 0021 (5 Dec 2026): {D.Q("A requested interactive architecture or data-flow document may carry one second reviewed controller: the `<script data-diagram-explore>` block in `assets/template-explore.html`.","docs/adr/0021-optional-connection-exploration-controller.md")} {D.Q("Static remains the default.","docs/adr/0021-optional-connection-exploration-controller.md")} {D.Q("Exploration is used only when the reader asks for an interactive document.","docs/adr/0021-optional-connection-exploration-controller.md")} The gallery index labels it “01e Architecture · interactive topology”. No PNG in docs/screenshots; template-explore.html is the shipped example and self_check.py accepts it.',
 callouts([f'<b>What you do.</b> {D.Q("Hover or focus a service to trace its connections. Click, tap or press Enter to pin it. Press Escape to restore the map.",SK+"assets/template-explore.html")} The example filters HTTP, Kafka and SQL; a service directory lists each node.',
  f'<b>Document data, not code.</b> {D.Q("Use one `data-explore-root` containing one graph.",SKM)} {D.Q("Give each service group a unique `data-node` key; wrap each arrow and its label in one group with `data-from`, `data-to`, and `data-kind`.",SKM)} {D.Q("The endpoints must match node keys and every kind must have a labeled filter.",SKM)}',
  f'<b>Complete without the script.</b> {D.Q("The full graph and every description stay readable in the initial, script-free and printed document","docs/adr/0021-optional-connection-exploration-controller.md")}. {D.Q("A document carries either the motion controller or the exploration controller, never both.","docs/adr/0021-optional-connection-exploration-controller.md")}',
  f'<b>What ships.</b> assets/template-explore.html (order-processing: Gateway, API, Kafka, Worker, Database) plus the byte-pinned <code>data-diagram-explore</code> controller. lint-skin.py and self_check.py compare the script to the template. Architecture or data-flow only, and only when asked.']))
s_types=f'<section id="types">{head("The Types","Every Type Is A Reference File With Rules And Anti-Patterns","Pick a type. The tag is the row from references/visual-type-guide.md; How it works lists the reference file’s layout conventions; the quotes are its own anti-patterns, all checked at build time. Timeline now owns Route strip (distances to scale, explicit axis breaks). Long swimlanes (>500 viewBox units) repeat faint lane names.")}{explorer("ty","types")}</section>'
s_gal=sec('gallery','Gallery','The Repo’s Own Renders For 54 Types','Screenshots shipped in docs/screenshots, one per type, including git graph, schedule network, packet structure (bit-boundary ruler) and procedure chart (people and paperwork). Still 54 type shots; no new type PNG in this jump (docs/screenshots also still has import-drawio.png and quadrant-consultant.png), and no screenshot of the explore template, the three presets, Route strip, or the long swimlane. Click to enlarge.',gchips('gdd',FK)+gal('gdd',GI))
s_cmd=f'<section id="commands">{head("Commands And Scripts","Importers Parse; The Skill Redraws","Seven slash commands drive the workflow. Twelve skill scripts do the deterministic work (export_png.py, export_pdf.py, and MCP render/PNG/PDF need Playwright); still no new skill script in this jump. "+D.Q("Twelve helpers ship *inside* this skill",SKM)+", and repo-only verify-*/lint-*/build-* helpers live in the checkout. MCP export now refuses a file that fails self_check or geometry. Issue drafts stay local until the user approves; <code>DIAGRAM_DESIGN_AUTO_REPORT</code> is gone from SKILL.md, reporting.md, and every <code>.py</code> file. Claude Desktop installs from the marketplace or a release ZIP with no terminal. I ran verify_geometry.py --all, verify_problem_investigation.py --all, verify-contrast.py --all-presets, mermaid_extract.py and drawio_extract.py on the shipped fixtures, verify-route-strip.py on the three Route strip examples, build-claude-skill-zip.py --check, report_issue.py --help, and listed mcp_server.py tools at 987b526.")}{explorer("cm","commands")}</section>'
s_ap=sec('antipatterns','Taste','It Names The Slop It Refuses To Make','The universal anti-patterns from references/drawing-checklist.md (SKILL.md §4 now points there), verbatim.',table(['Anti-pattern','Why it fails'],uaprows))
s_find=sec('findings','What I Found Running It','The Code Is Solid; The Changelog Is Not','Earlier pins ran the 74 repository checks and the original skill scripts. At 95425dd (v2.6.275) I re-ran geometry, ZIP --check, extractors, verify_problem_investigation.py --all, verify-contrast.py --all-presets, and self_check.py. At 987b526 (v2.6.286) I re-ran those plus verify-route-strip.py on the three Route strip examples. export_pdf.py was read, not executed (needs Playwright).',
 table(['Run','Result','Note'],[
  ['74 repo checks, first pass (7a12007)','59 pass, 15 fail','12 verifiers exit 2 when given no paths; 3 Playwright tests fail before Chromium is installed.'],
  ['Same 15, rerun correctly (7a12007)','15/15 pass','After <code>playwright install chromium</code> and adding <code>--all</code> (or <code>--shipped</code> for verify-motion).'],
  ['self_check.py over 217 assets (7a12007)','215 OK, 2 FAIL','icons.html and index.html are galleries, not diagrams; exit code 1 for the batch.'],
  ['self_check.py over 253 assets (95425dd)','251 OK, 2 FAIL','Same two failures (icons.html, index.html). template-explore.html still passes.'],
  ['self_check.py over 257 assets (987b526)','255 OK, 2 FAIL','Same two failures. Four new HTML assets: example-timeline-route-strip{,-dark,-full}.html and example-swimlane-long.html. template-explore.html still passes.'],
  ['3 extractors on fixtures (7a12007)','pass','draw.io: 12 nodes / 8 edges, node budget flagged OVER (max 9). That 12 is the source IR count, not the balanced redraw cap.'],
  ['drawio_extract.py fixture (987b526)','12n/8e OVER','scripts/fixtures/sample-architecture.drawio still 12 drawable nodes / 8 edges, budget nodes OVER (max 9), edges ok (max 12). Filename still markdown-escaped.'],
  ['export_svg / export_png (7a12007)','pass','9 KB SVG and 38 KB PNG from example-waterfall.html.'],
  ['plantuml_extract.py fixtures (f6db0de)','pass','sequence 3n/8e, class 4n/3e, adversarial labels kept as data. No PlantUML runtime.'],
  ['verify_geometry.py --all (95425dd)','253 files, 0 findings','Inherited SVG-marker arrows (#635).'],
  ['verify_geometry.py --all (987b526)','257 files, 0 findings','Four new assets in this jump. Stdlib only; no network.'],
  ['verify-route-strip.py (987b526)','3 examples, exit 0','example-timeline-route-strip{,-dark,-full}.html. Silent on success. --all skips non-strip figures.'],
  ['mermaid_extract.py fixtures (987b526)','pass','sankey 5n/6e; classDiagram 10n/8e (clicks discarded); gitGraph 3 lanes / 8 commits; adversarial still a 10-node flowchart. Did not execute Mermaid.'],
  ['verify_problem_investigation.py --all (987b526)','1 file, OK','example-problem-investigation.html.'],
  ['verify-contrast.py --all-presets (987b526)','3 presets, 90 OK','blueprint, graphite, mono-print. Text 4.5:1, essential marks 3:1, both skins.'],
  ['build-claude-skill-zip.py --check (987b526)','184 files, 3,154,595 bytes','Was 179 files / 3,109,193 bytes at 95425dd. Margin is now 15 (was 20); uncompressed cap is 29,999,999 bytes (was 30 MiB).'],
  ['mcp_server.py tools (987b526)','check, render, export','Export description now says it is refused while check reports any problem. render and export not executed (Playwright / file write).'],
  ['report_issue.py --help (987b526)','prints usage','<code>DIAGRAM_DESIGN_AUTO_REPORT</code> is absent from every <code>.md</code> and <code>.py</code> file. Duplicate search is <code>--check-duplicates</code>, opt-in.'],
  ['export_pdf.py','source read, not run','Needs Playwright Chromium.'],
  ['git status after all runs','clean','No files written into the repo.']])+
 verdict([('Gap','CHANGELOG still Unreleased','CHANGELOG.md still parks the ZIP builder, MCP server, skin presets, Mermaid sankey/class/gitGraph, WCAG gate, system fonts, darker accent, geometry overlap, Route strip, and MCP export-refuses-checks under [Unreleased] even though 2.6.286 shipped. The Unreleased gallery line still says 44 types; SKILL.md numbers 54.'),
  ('Gap','plugin.json export line','The Claude plugin description still says “Exports SVG and PNG.” PDF is a first-class /export-diagram format. Unchanged from d493a68.'),
  ('Gap','SKILL.md metadata version','plugin.json says 2.6.286; SKILL.md metadata still says 2.6.'),
  ('Copy','AUTO_REPORT removed','#693 deleted <code>DIAGRAM_DESIGN_AUTO_REPORT=1</code> from SKILL.md. reporting.md now says run <code>--submit</code> only after explicit approval and leave a draft without a reply. The name is gone from every <code>.py</code> file too (it was never implemented).'),
  ('Gap','Preset brand-handoff stale','style-guide.md maps brand-handoff JSON onto existing semantic-role and typography rows. The three shipped presets still say to paste JSON into a new section.'),
  ('Gap','Playwright is a silent prerequisite','PNG export, PDF export, and MCP render need a downloaded Chromium. The export command documents this; the test scripts just crash with a stack trace.'),
  ('Bug','Escaped IR headers','drawio_extract and excalidraw_extract print the file name markdown-escaped (<code>sample\\-architecture\\.drawio</code>); mermaid_extract does not.'),
  ('Copy','No evidence, no arrow','type-architecture.md (and type-data-flow.md) now require an import, spawn, network call, or write/read as evidence before drawing a codebase edge. Folder names and README stage order are leads, never edges.'),
  ('Copy','Untrusted-input stance in parsers','The Excalidraw and Mermaid extractors treat labels as data and discard links and payloads. That is the right default for anything an agent reads.'),
  ('Copy','Pinned explore controller','template-explore.html is a complete document; lint-skin.py and self_check.py refuse a custom script. The author supplies <code>data-node</code> / <code>data-from</code> / <code>data-to</code> / <code>data-kind</code> only.')]))
s_steal=sec('yours','Build Your Own','What To Steal',''.join([]),steal([('One reference file per output type.','Each has Best for, layout rules and anti-patterns. The agent loads only the one it needs.'),
 ('Route by meaning before layout.','A semantic pattern picks the behavior; the type picks geometry.'),('Gate on brand tokens.','Refuse to ship defaults into a branded project without asking.'),
 ('Ship complete skins as loadable profiles.','blueprint, mono-print and graphite are full style guides with reserved slugs; load copies them into the user library, list does not.'),
 ('Pin the interactive controller.','template-explore.html is a complete document; the agent fills data-node / data-from / data-to / data-kind and must not rewrite the script.'),
 ('Confirm the plan in one message.','Type, size and what the budget cuts, before drawing.'),('Ship the checker.','self_check.py lets the agent verify its own file.'),
 ('Show a scrubbed draft before filing.','report_issue.py redacts paths, emails and secrets, then waits for --submit. Duplicate search is opt-in.'),
 ('Check as an MCP action.','mcp_server.py runs the same geometry findings over stdio so the agent can fix without looking at a picture. Export refuses a file that fails those checks.'),
 ('No evidence, no arrow.','A codebase diagram’s edges come from imports, spawns, network calls, or write/read pairs, not from folder names.')]))
s_src=sec('sources','Sources','Everything Here Is Checked','Each quote on this page is compared with its source file at build time; the build fails on any mismatch.',
 srcs([D.L(SKM),D.L(VTG),D.L(CHK),D.L(REP),D.L(SK+'references/profiles.md'),D.L(SK+'references/onboarding.md'),D.L(SK+'references/style-guide.md'),D.L(SK+'references/output-spec.md'),D.L(SK+'references/presets/blueprint.md'),D.L(SK+'references/presets/mono-print.md'),D.L(SK+'references/presets/graphite.md'),D.L(SK+'references/semantic-patterns.md'),D.L(SK+'references/type-architecture.md'),D.L(SK+'references/type-timeline.md'),D.L(SK+'references/type-swimlane.md'),D.L(SK+'assets/template-explore.html'),D.L('docs/adr/0021-optional-connection-exploration-controller.md'),D.L(SK+'references/doctor.md'),D.L(C+'doctor.md'),D.L(C+'import-drawio.md'),D.L(C+'import-mermaid.md'),D.L(SK+'references/type-packet-structure.md'),D.L(SK+'references/type-procedure-chart.md'),D.L(SK+'references/export.md'),D.L(C+'export-diagram.md'),D.L(S+'export_svg.py'),D.L(S+'export_pdf.py'),D.L(S+'report_issue.py'),D.L(S+'mcp_server.py'),D.L(S+'verify_geometry.py'),D.L(S+'verify_problem_investigation.py'),D.L(S+'mermaid_extract.py'),D.L('scripts/build-claude-skill-zip.py'),D.L('scripts/verify-arc-diagram.py'),D.L('scripts/verify-motion.py'),D.L('README.md'),D.L('CHANGELOG.md'),D.L('.claude-plugin/plugin.json'),f'<a href="https://github.com/cathrynlavery/diagram-design">github.com/cathrynlavery/diagram-design</a>']))
nav=[('top','Overview'),('how','How it works'),('skins','Skins'),('explore','Explore'),('types','Types'),('gallery','Gallery'),('commands','Commands'),('antipatterns','Anti-patterns'),('findings','Findings'),('yours','Build your own'),('sources','Sources')]
JS=explorer_js('ty','dd-ty',types,list(FAM))+explorer_js('cm','dd-cm',cmds,['Commands','Shipped presets','Templates','Skill scripts','Repo scripts'])
D.finish()
n=build('diagram-design','Inside Diagram Design',nav,hro+s_how+s_skins+s_explore+s_types+s_gal+s_cmd+s_ap+s_find+s_steal+s_src,
 f'Compiled 22 Oct 2026, updated 27 Dec 2026 to cathrynlavery/diagram-design @ 987b526 (v2.6.286; 22 commits / 11 version bumps since 95425dd / 2.6.275). Types: still 54. Skill scripts: still 12. Semantic patterns: 11 (Route strip → Timeline, #671). SKILL.md slimmed under Antigravity’s 24,000-byte limit (#696): type table → visual-type-guide.md, anti-patterns/taste gate → drawing-checklist.md, issue filing → reporting.md. {D.Q("No evidence, no arrow.",SK+"references/type-architecture.md")} (#695). Long swimlanes &gt;500 viewBox units repeat faint lane names (#690). MCP export refused while check reports any problem (#637). {D.Q("Keep drafts local and get explicit approval before filing each public issue.",SKM)} — `DIAGRAM_DESIGN_AUTO_REPORT` removed (#693). Claude Desktop: {D.Q("Pick one. Both work without a terminal.","README.md")} (#710). ZIP --check 184 files / 3,154,595 bytes. verify_geometry.py --all 257/0, self_check.py 255 OK / 2 FAIL, verify-route-strip.py on three examples, mermaid_extract and drawio_extract on shipped fixtures, verify_problem_investigation.py --all, verify-contrast.py --all-presets. CHANGELOG.md still parks ZIP, MCP, presets, Route strip, and MCP export-refuses-checks under [Unreleased]; the Unreleased gallery line still says 44 types; plugin.json still says “Exports SVG and PNG.” SKILL.md metadata is still 2.6.) · every quote is checked against its source file at build time · not affiliated with the author.',JS)
print('built',n,'types',len(types),'cmds',len(cmds),'gallery',len(GI),'uap',len(uaprows),'sp',len(sprows))
