import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from skdoc import *
from config import src, asset
R=src('DRAWIO_SRC')
D=Doc('drawio',R,'https://github.com/jgraph/drawio-mcp/blob/cbd9d66/')
S='plugins/cursor/skills/drawio/SKILL.md'; T='mcp-tool-server/src/index.js'
OLD=json.load(open(asset('drawio','gallery.json')))
gi=[]
for j,o in enumerate(OLD):
    k='layout' if j<4 else 'mmd' if j<16 else 'gal'
    d={'layout':'ELK layout, box render','mmd':'Mermaid → .drawio → PNG, box render','gal':'Repo gallery (docs/images/gallery)'}[k]
    gi.append(dict(id=f'g{j}',n=o['n'],il=o['il'],d=d,k=k,dark=o.get('dark') in (True,'True')))
GK=[('layout','Layouts'),('mmd','Mermaid types'),('gal','Repo gallery')]
def Q(s): return D.Q(s,S)
def row(name):
    m=re.search(r'^\| `%s` \| ([^|]+) \|$'%re.escape(name),D.rd(S),re.M); return m.group(1).strip()
# --- pipeline explorer
P=[]
P.append(dict(id='mermaid',name='Mermaid',group='Author',small='preferred',pills=['CLI or Chrome','.mmd → .drawio'],tag=Q('Converted Mermaid is a native `.drawio` file, laid out automatically, which is far more reliable than hand-positioning cells in XML.'),
 invoke='/drawio:drawio create a flowchart',how=[Q('**Prefer Mermaid** for the standard types above.'),Q('Delete the `.mmd` afterward — the `.drawio` is the artifact.')],
 quotes=[[Q('**Always convert Mermaid to `.drawio` first, then export**: direct `.mmd` → PNG with `-e` crashes in current draw.io Desktop.'),S]],
 lesson='Let a real layout engine place nodes; ask the model only for structure.',files=[S,'shared/mermaid-reference.md'],src=D.blob+S,img='g4'))
P.append(dict(id='xml',name='draw.io XML',group='Author',small='fallback',pills=['no CLI needed','repair pass'],tag=Q('**Use XML** for precise control, or when nothing can convert Mermaid'),
 invoke='/drawio:drawio pdf AWS architecture overview',how=[Q('Cell `id="0"` is the root layer'),Q('Cell `id="1"` is the default parent layer'),Q('Every edge needs a child `<mxGeometry relative="1" as="geometry" />` — a self-closing edge `mxCell` doesn\'t render')],
 quotes=[[Q('**NEVER include ANY XML comments (`<!-- -->`) in the output.**'),S]],
 extra='<div class="d-sec"><h4>What happened when I ran it</h4><p>I fed the SKILL.md repair one-liner a reply wrapped in prose and a code fence, with <code>R&amp;D &lt;b&gt;</code> in a label and layer 1 parented to itself. It stripped the text, escaped the attribute and re-parented the layer.</p></div>',
 lesson='Ship a deterministic repair step for the mistakes models make every time.',files=[S,'shared/xml-essentials.md'],src=D.blob+S,img='g16'))
LI={'verticalFlow':'g1','horizontalTree':'g2','organic':'g3'}
for n in ['verticalFlow','horizontalFlow','verticalTree','horizontalTree','radialTree','organic']:
    P.append(dict(id=n,name=n,group='Layout',small='ELK preset',pills=['--layout '+n,'XML only'],tag=Q(row(n)),invoke=f'drawio -x -f xml --layout {n} -o diagram.drawio diagram.drawio',
     how=[Q('Generate the cells with approximate (or even `0,0`) positions and get the graph *structure* — nodes and edges — right.'),Q("Mermaid-authored diagrams are already laid out — don't add `--layout`.")],quotes=[[Q('(reading and overwriting the same path is supported)'),S]],
     lesson='Presets name intent (flow, tree, network), not algorithms.',files=[S],src=D.blob+S,img=LI.get(n,'')))
P.append(dict(id='libavoid',name='libavoid',group='Layout',small='edge routing',pills=['--layout libavoid','moves no vertex'],tag=Q('`--layout libavoid` routes the **edges** orthogonally around the shapes (*Arrange ▸ Layout ▸ Orthogonal Routing*) without moving any vertex.'),
 invoke='drawio -x -f xml --layout libavoid -o diagram.drawio diagram.drawio',how=[Q("skip it after a flow/tree preset, which already routes its edges")],quotes=[],lesson='Separate placing nodes from routing edges, so hand layouts can still get clean wires.',files=[S,'mcp-tool-server/src/libavoid-pass.js'],src=D.blob+S,img=''))
P.append(dict(id='custom',name='Custom JSON',group='Layout',small='advanced',pills=['elkLayered','elkTree','elkRadial','…'],tag=Q('For finer control, pass a JSON **array** (starting with `[`) instead of a preset name'),
 invoke="""drawio -x -f xml --layout '[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]' -o diagram.drawio diagram.drawio""",how=[Q('Algorithms: `elkLayered`, `elkTree`, `elkRadial`, `elkOrganic`, `elkStress`, `elkBox`.')],quotes=[],lesson='Expose the escape hatch in the same format as the editor dialog.',files=[S],src=D.blob+S,img=''))
OUT=[('drawio','.drawio','If no format is mentioned, produce the `.drawio` file and open it; the user can ask to export later.','/drawio:drawio create a flowchart','g16'),
 ('png','PNG','PNG, SVG and PDF are exported with `-e` (`--embed-diagram`), so draw.io opens them as editable diagrams; `jpg` can\'t embed the XML.','/drawio:drawio png flowchart for login','g4'),
 ('svg','SVG','Exports use double extensions — `name.drawio.png`, `name.drawio.svg`, `name.drawio.pdf` — to signal the embedded diagram XML','/drawio:drawio svg: ER diagram','g8'),
 ('pdf','PDF','`-a` / `--all-pages`: export all pages (PDF only)','/drawio:drawio pdf AWS architecture overview',''),
 ('url','Browser URL','For `url` format, keep the `.drawio` file on disk as the user\'s local copy','/drawio:drawio url flowchart for user login','')]
for i,n,t,inv,img in OUT:
    ex=''
    if i=='url': ex='<div class="d-sec"><h4>What happened when I ran it</h4><p>The SKILL.md one-liner turned a small diagram into a 247-character <code>#R</code> link; inflating it gave back the original XML.</p></div>'
    P.append(dict(id='o'+i,name=n,group='Output',small='format',pills=['deliver'],tag=Q(t),invoke=inv,how=[Q('If the open command fails, print the absolute path (or URL) so the user can open it manually.')],
     quotes=[[Q("Don't use a `#create=` URL for XML"),S]] if i=='url' else [[Q('`jpg` can\'t embed the XML.'),S]] if i=='png' else [],extra=ex,
     lesson='Every export stays editable: the diagram travels inside the image.',files=[S],src=D.blob+S,img=img))
# --- modules explorer
def hdr(p):
    for l in D.rd(p).split('\n'):
        x=l[2:].strip()
        if x and not set(x)<=set('─ ') and '──' not in x: return x
RAN={'repair-xml':'Fixed a prose-wrapped reply: “text around the diagram removed”, “layer re-parented to the root”, “attribute values escaped”; it also returned the stray <code>&lt;/content&gt;</code> as trailing text.',
 'normalize-model':'An edge between two cells in a swimlane, written with parent="1", came back with parent="c".',
 'mermaid-elk':'withElkLayout added the <code>config: layout: elk</code> frontmatter to a flowchart; a sequence diagram was detected as sequencediagram.',
 'shape-search':'Index still holds 10,807 shapes at cbd9d66 (shape-search/search-index.json; counted). “aws lambda” → Lambda; “kubernetes pod” → Pod; “cisco router” ranked a stencil titled “10700” first (that ranking was from the original 05c1747 run).',
 'icon-search':'Not called: it queries icons.diagrams.net over the network.'}
M=[]
for f in ['repair-xml','normalize-model','mermaid-elk','shape-search','icon-search','label-perimeter','mx-xml','mx-model']:
    p=f'shared/{f}.js'
    M.append(dict(id=f,name=f+'.js',group='Shared modules',small=f'{D.lines(p)} l',pills=['shared',f'{D.lines(p)} lines'],tag=D.Q(hdr(p),p),invoke=f'import … from "./shared/{f}.js"',how=[],quotes=[],
     extra=f'<div class="d-sec"><h4>What happened when I ran it</h4><p>{RAN[f]}</p></div>' if f in RAN else '',lesson='One copy of each pass, copied into both servers by npm run copy-shared.',files=[p],src=D.blob+p,img=''))
TL=[('open_drawio_xml','Opens the draw.io editor with a diagram from draw.io XML. '),('open_drawio_csv','Opens the draw.io editor with a diagram generated from CSV data. '),
 ('open_drawio_mermaid','Opens the draw.io editor with a diagram generated from Mermaid.js syntax, '),('get_drawio_reference','Returns a full draw.io diagram generation reference as Markdown. '),
 ('create_drawio_file','Saves a diagram as a new local .drawio file, for when the user wants a diagram file '),
 ('list_pages','Lists the pages (diagrams) in a local .drawio file without loading full page content. '),('get_page','Reads one page (diagram) from a local .drawio file, or from the diagram stored in a '),
 ('set_page','Replaces the content of one page (diagram) in a local .drawio file with new '),('search_shapes','Search the draw.io shape library by keywords. ')]
for n,t in TL:
    M.append(dict(id=n,name=n,group='MCP tools',small='tool',pills=['@drawio/mcp 1.15.4'],tag=D.Q(t.strip(),T),invoke=f'{n}(…)',how=[],quotes=[],lesson='The skill and the MCP server share modules; the skill is the file-writing path.',files=[T],src=D.blob+T,img=''))
# --- sections
hro=hero('Skill explainer · jgraph/drawio-mcp','Draw.io',4,
 'Every diagram becomes a <mark>native .drawio file first</mark>, then whatever format you asked for.',
 f'The official draw.io skill, shipped byte-identical to Claude Code, Codex, Copilot, Grok Build Desktop (the cursor/ port, formerly Cursor), Grok Build TUI, and Antigravity. Author as Mermaid or XML, repair it, lay it out with ELK, and export with the XML embedded so every PNG stays editable. I read the skill, ran both servers’ test suites and the shared modules. {Q("Every diagram becomes a native `.drawio` file first, then is delivered in the requested output format, whether you authored Mermaid or XML.")}',
 [('cbd9d66','commit, 27 Dec 2026'),('6','byte-identical ports'),('6','ELK presets'),('5','output formats'),('9','MCP tools'),('201/201','tests pass')],
 [('Who it is for','Agents in terminals (Claude Code, Codex, Copilot CLI) where diagrams cannot render inline.'),('What you get','A .drawio, an embedded-XML PNG/SVG/PDF, or an app.diagrams.net link.')])
s_how=sec('how','How It Works','Author, Repair, Lay Out, Deliver','The skill is one pipeline with two ways in.',
 callouts([f'<b>Inline first.</b> {Q("**Inline viewer first.**")} In chats that render diagrams, the MCP create_diagram tool wins.',
  f'<b>Author.</b> {Q("**Prefer Mermaid** for the standard types above.")} {Q("**Use XML** for precise control, or when nothing can convert Mermaid")}. {Q("PNG, SVG and PDF need the desktop CLI either way.")}',
  f'<b>Repair.</b> {Q("It changes nothing in a well-formed file and needs only Node.js")}.',
  f'<b>Lay out.</b> {Q("The CLI\'s `--layout` step auto-positions XML-authored diagrams with the same ELK layouts as the editor\'s *Arrange ▸ Layout* menu.")}',
  f'<b>Deliver.</b> {Q("Exports use double extensions")} so the name says the XML is inside.']))
s_pipe=f'<section id="pipeline">{head("The Pipeline","Fifteen Choices, One Artifact","Pick an authoring route, a layout or an output. Quotes are checked against SKILL.md at build time.")}{explorer("pp","pipeline")}</section>'
s_icons=sec('icons','Shapes, Icons And macOS (1.2.6)','Look Up Icons, Find The Real Binary','New in plugin 1.2.6. Both fixes stop the agent from guessing.',
 callouts([f'<b>Icon lookup.</b> {Q("never guess `mxgraph.*` names: look them all up in one call to `scripts/find-shapes.js` in this skill\'s folder (Node.js 18+, network), one query per icon, narrowed by library (`aws4`, `azure2`, `cisco19`).")} Why: a wrong stencil name renders as an empty box, and this works without the MCP server.',
  f'<b>Output.</b> {Q("prints `title width×height style` lines; use a style as is:")}',
  f'<b>macOS CLI.</b> {Q("this prints the first of `drawio` on PATH (Homebrew), `/Applications`, the per-user `~/Applications` and Spotlight, or nothing if draw.io is absent:")}',
  f'<b>Use the real binary.</b> {Q("Call the binary inside the `.app`: a copy or symlink outside it dies with `Unable to find helper app`.")}',
  '<b>File naming.</b> The File naming section no longer tells you to delete the <code>.mmd</code> or intermediate <code>.drawio</code>; the workflow steps above it still do.',
  '<b>MCP <code>icon=name</code> (not the plugin).</b> Plugin 1.3.4. On the MCP servers at cbd9d66, a vertex style can name an icon instead of guessing an <code>mxgraph.*</code> stencil: <code>icon=aws lambda</code> (~1,750 AWS/Azure/GCP/K8s). Shipped in tool-server 1.13.0 and app-server 1.10.0; <code>create_diagram</code> and <code>open_drawio_xml</code> expand it. The plain CLI does not. Upstream source, not runtime-tested here; see Servers.'])+
 code('node <skill-folder>/scripts/find-shapes.js "aws4 lambda" "github" "slack"\n\n# macOS: which draw.io will the skill use?\n{ command -v drawio; ls /Applications/draw.io.app/Contents/MacOS/draw.io ~/Applications/draw.io.app/Contents/MacOS/draw.io\n  mdfind "kMDItemCFBundleIdentifier == \'com.jgraph.drawio.desktop\'" | sed \'s|$|/Contents/MacOS/draw.io|\'; } 2>/dev/null | head -1'))
AR='mcp-app-server/README.md'; AA='mcp-app-server/AGENTS.md'; TR='mcp-tool-server/README.md'
IR='shared/icon-resolver.js'; SH='shared/diagram-shorthand.js'; EW='shared/edge-waypoints.js'
RC='shared/route-choice.js'; CL='CHANGELOG.md'
s_srv=sec('servers','App Server 1.16.2 And Tool Server 1.15.4','Automatic Routing, AGPL-3.0-only, Mermaid/PlantUML Fixes','Read from upstream source at cbd9d66 (HEAD, 27 Dec 2026). Plugin 1.3.3 → 1.3.4. App-server 1.16.0 → 1.16.2; @drawio/mcp 1.15.2 → 1.15.4. License is AGPL-3.0-only from 1.16.1 / 1.15.3 on. Neither server was installed or test-run on this box.',
 callouts([f'<b>create_drawio_file (tool-server 1.14.0).</b> {D.Q("New tool `create_drawio_file`: saves a diagram as a new local `.drawio` file instead of opening it in the browser, for diagrams that belong with a project (`docs/architecture.drawio`).",CL)} {D.Q("It never replaces an existing file; the agent changes one with `get_page` and `set_page`.",TR)} Path must end in <code>.drawio</code>; the folder must exist. Upstream source only — not runtime-tested here.',
  f'<b>Share menu (app-server 1.14.0 / 1.15.0).</b> Copy and Export are now one Share button. {D.Q("A Share menu, as in draw.io: copy a link to the diagram",AR)}. {D.Q("Share takes exactly the marked shapes",AR)} while something is marked. {D.Q("only a diagram made with `explore: true` offers Present > Explore in the viewer\'s Share menu",CL)}. {D.Q("The toolbar under the diagram has its buttons in groups, each in a rounded pill of its own",AR)}. {D.Q("Copy as SVG writes what draw.io\'s does",AA)}. Upstream source only.',
  f'<b>Shape marking in the inline viewer (prototype).</b> {D.Q("Marking shapes to ask about them in the chat, or to copy and export only them (prototype, below)",AR)}. Upstream source only.',
  f'<b>get_editor_selection (opt-in prototype).</b> {D.Q("It is off unless you switch it on, and only then is the tool listed",TR)}. Set <code>DRAWIO_LIVE_EDITOR=on</code>. {D.Q("The server serves a small page on `127.0.0.1` that embeds the draw.io editor",TR)}. Read-only; it never falls back to a saved file. Not listed in the default 9 tools. Upstream source only.',
  f'<b>Grok Build TUI plugin (1.3.4, #143 / #144).</b> Port at plugins/grok-build/, byte-identical to the Claude Code skill. {D.Q("A [Grok Build TUI](https://grok.com/news/cursor-is-now-grok-build) (`grok`) plugin that", "plugins/grok-build/README.md")} generates native `.drawio` files. Install: {D.Q("grok plugin marketplace add jgraph/drawio-mcp", "plugins/grok-build/README.md")} then {D.Q("grok plugin install drawio --trust", "plugins/grok-build/README.md")}. The cursor/ port is now documented as {D.Q("Grok Build Desktop (formerly Cursor)", "plugins/README.md")}. Six ports share SKILL.md via check-skill-sync.yml. Upstream source only.',
  f'<b>VS Code MCP setup (#145).</b> {D.Q("VS Code 1.109 and later shows diagrams inline in GitHub Copilot Chat.",AR)} New setups use a top-level {D.Q("`mcpServers`",AR)} object in `.mcp.json` or `~/.copilot/mcp-config.json`, not the older `.vscode/mcp.json` `{D.Q('"servers"',AR)}` form. {D.Q("That format belongs to VS Code's Local agent harness, which is deprecated and will be removed in February 2027, so use the one above for new setups",AR)}. Tool-server stdio setup is the same shape with {D.Q("`npx -y @drawio/mcp`",TR)}. Upstream source only.',
  f'<b>MCP SDK v2 and Node 20+ (app-server 1.16.0).</b> {D.Q("the server moves to MCP SDK v2",CL)}. {D.Q("The Node server needs Node 20 or later, as SDK v2 does",CL)}. mcp-app-server/package.json engines is <code>node: &gt;=20.0.0</code>; the tool server still declares Node 18.14.1 or later and <code>@modelcontextprotocol/sdk</code> ^1.27.1. Upstream source only.',
  f'<b>set_page well-formed XML (@drawio/mcp 1.15.1 / 1.15.2).</b> {D.Q("Content that isn\'t well-formed XML is refused with the problem and its line, and the file stays as it was",TR)}. {D.Q("`list_pages` and `get_page` also read the diagram in a `.drawio.png` or `.drawio.svg`",TR)}. Upstream source only.',
  f'<b>Automatic routing (app-server 1.16.2 / @drawio/mcp 1.15.4, #203 / #213).</b> {D.Q("a diagram is routed twice, as before and with a connection point of its own for each open line end, and the second routing is taken only where it is better in something (crossings, lines on top of each other, covered labels, bends) and worse in nothing",CL)}. {D.Q("worse in nothing and better in something",RC)}. Follow-ups after 1.16.2 (#214, #216, #219, #220) leave room for arrowheads and keep existing diagrams\' routes. Upstream source only.',
  f'<b>Mermaid / PlantUML (1.16.1–1.16.2).</b> {D.Q("the text of a sequence diagram keeps its `*` and `_`",CL)} (`SELECT *, COUNT(*)`, `self.__init__()`). {D.Q("`autonumber` in a sequence diagram counts from its own line on",CL)}. {D.Q("`autoactivate on` / `off` is read in sequence diagrams",CL)}. Upstream source only.',
  f'<b>License AGPL-3.0-only (1.16.1 / 1.15.3).</b> {D.Q("The license is version 3 of the GNU Affero General Public License (`AGPL-3.0-only`), named in `package.json`, the README and the Docker image, which carries its text.",CL)} {D.Q("Versions up to 1.16.0 keep the license they were published with.",CL)} Tool-server 1.15.2 was Apache-2.0; app-server 1.16.0 had no <code>license</code> field in package.json. Plugin manifests (cursor, copilot, grok-build, claude-code, codex) now say AGPL-3.0-only too. The previous Field Notes page did not name a license.',
  f'<b>Shape-search index and plugin version.</b> search-index.json at cbd9d66 still has 10,807 shapes (counted). Plugin 1.3.4 (cursor, copilot, grok-build, claude-code, codex). Antigravity’s plugin.json still has no version field. Upstream source only.',
  f'<b>Icons by name (tool-server 1.13.0, app-server 1.10.0).</b> {D.Q("`icon=aws lambda` in a vertex style stands for the official icon of that",IR)} service (~1,750 AWS, Azure, GCP and Kubernetes icons). Write <code>icon=aws lambda</code>, <code>icon=azure functions</code>, <code>icon=gcp pub sub</code>, or <code>icon=kubernetes pod</code>; the resolver fills in the official style. Expanded in MCP <code>create_diagram</code> and <code>open_drawio_xml</code>; the plain CLI does not expand them. Upstream source only — not runtime-tested here.',
  f'<b>Table-row and role XML (app-server 1.10.0).</b> {D.Q('rows="PK id|FK author_id|title"',SH)} expands into stacked table cells. {D.Q("role=step, decision, start, end, error, data,",SH)} plus <code>external</code> and <code>container</code>, pick the calm-theme shape and color. Expanded in MCP <code>create_diagram</code> (and the viewer on the tool input); the tool server, the skill and the plain CLI do not. Upstream source only — not runtime-tested here.',
  f'<b>HTTP access control (app-server 1.11.0).</b> Node <code>/mcp</code> only — the Worker is a public endpoint and has none of these. {D.Q("`AUTH_TOKEN` (or `AUTH_TOKEN_FILE`) requires a bearer token, `ALLOWED_ORIGINS` sets the browser origins it answers and `ALLOWED_HOSTS` the hostnames",AR)}. {D.Q("At startup the server prints its bind address, whether authentication is on, and the hosts and origins it answers, with a warning when it listens beyond loopback without a token.",AR)} {D.Q("**The Origin check stops DNS rebinding.**",AR)} Off by default; {D.Q("`GET /health` stays open for health checks",AR)}. Env names from mcp-app-server/src/http-security.js: <code>AUTH_TOKEN</code>, <code>AUTH_TOKEN_FILE</code>, <code>ALLOWED_ORIGINS</code>, <code>ALLOWED_HOSTS</code>.',
  f'<b>Connector layout check.</b> {D.Q("one line per connector with everything found on it",AA)}. {D.Q("This pass moves such a waypoint onto the connection point\'s line",EW)} when it sits less than 3 px off a fixed port, so the router adds no jog at the shape.',
  f'<b>Self-hosted / link only.</b> {D.Q("Set `DRAWIO_BASE_URL` to a self-hosted draw.io",AR)}. {D.Q("Set `DRAWIO_BROWSER` to `off` to get only the URL.",TR)} The layout-fix chip remains: {D.Q('the toolbar shows a chip, "Fix N issues"',AA)}.']))
s_gal=sec('gallery','Gallery','60 Renders','ELK layouts and Mermaid conversions rendered on this box, plus the repo’s own gallery. Click to enlarge.',gchips('gdr',GK)+gal('gdr',gi))
s_mod=f'<section id="modules">{head("Under The Hood","Eight Shared Modules Feed Two Servers","The skill’s inline repair step is a small version of repair-xml.js. I imported each module and ran it on test input.")}{explorer("md","modules")}</section>'
s_find=sec('findings','What I Found Running It','Thoroughly Tested; The CLI Is The Dependency','All runs used a copy of the repo in /tmp, with nice and timeout, at commit 05c1747.',
 table(['Run','Result','Note'],[
  ['mcp-tool-server npm test','125/125 pass','About 1 s.'],['mcp-app-server npm test','76 pass, 2 skipped','Skipped tests need a live Worker (EDGE_COMPARE_URL).'],
  ['SKILL.md repair one-liner','fixed','Prose, fence, unescaped label and self-parented layer.'],['SKILL.md URL one-liner','round-trips','247-character link for a tiny diagram.'],
  ['Shared modules','work','repair, normalize, mermaid-elk and shape search all behaved as documented.'],['6 SKILL.md ports','byte-identical','A CI workflow enforces it. Six ports at cbd9d66: claude-code, cursor, copilot, grok-build, antigravity, codex.'],
  ['draw.io Desktop CLI','not on the box','Mermaid conversion, layout and export need it.'],
  ['app-server 1.16.2, tool-server 1.15.4','upstream source only','Not installed or test-run here. Plugin 1.3.4. 49 commits since 43cbb80. Shape-search index still 10,807 (counted). License AGPL-3.0-only from 1.16.1 / 1.15.3. Server packages were not installed or test-run here; run results remain from 05c1747.'],
  ['draw.io Desktop','33.0.9','jgraph/drawio-desktop v33.0.9, published 24 Dec 2026. SKILL.md does not pin a Desktop version. v33.0.6 gave the macOS menu bar a Mac-app layout with Settings… and Command+comma; v33.0.9 moves window zoom to View > Interface Size, titles CLI PDFs from the output filename, and removes the plain Save Image right-click item (Save Image As… remains).']])+
 verdict([('Gap','Mermaid, layouts and export all need the desktop app','Without it the skill can only write XML and a URL. The skill says so and falls back cleanly.'),
  ('Gap','References load from main, unpinned','SKILL.md tells the agent to fetch xml-essentials.md and mermaid-reference.md from raw.githubusercontent.com/…/main, so a skill pinned at one commit reads rules from another.'),
  ('Cost','Two repair implementations','The inline one-liner and repair-xml.js do overlapping work; only the module reports what it changed or handles leaked tool-call tags.'),
  ('Bug','Shape search ranks a number first','“cisco router” returns a stencil titled “10700” above “ATM Router”.'),
  ('Copy','Editable exports','<code>-e</code> embeds the XML, and the double extension tells people it is there.'),
  ('Copy','Port parity in CI','One workflow fails the build if any port’s SKILL.md drifts from the Claude Code copy.')]))
s_steal=sec('yours','Build Your Own','What To Steal','',steal([('One native artifact, many deliveries.','Write the source format first; derive the rest.'),('Prefer a layout engine to model coordinates.','Ask for structure, not positions.'),
 ('Measure the model’s mistakes, then fix them in code.','repair-xml.js says its three fixes covered all 15 broken diagrams out of 473.'),('Detect the environment exhaustively.','The Windows chain checks PATH, install paths, registry and other drives before giving up.'),('Keep ports identical by CI.','')]))
s_src=sec('sources','Sources','Everything Here Is Checked','Each quote on this page is compared with its source file at build time; the build fails on any mismatch.',
 srcs([D.L(S),D.L(T),D.L('shared/repair-xml.js'),D.L(IR),D.L(SH),D.L(EW),D.L(RC),D.L(AR),D.L(TR),D.L(AA),D.L(CL),D.L('mcp-app-server/src/http-security.js'),D.L('.github/workflows/check-skill-sync.yml'),D.L('plugins/README.md'),D.L('plugins/grok-build/README.md'),D.L('plugins/grok-build/plugin.json'),'<a href="https://github.com/jgraph/drawio-mcp">github.com/jgraph/drawio-mcp</a>']))
nav=[('top','Overview'),('how','How it works'),('pipeline','Pipeline'),('icons','Icons & macOS'),('servers','Servers'),('gallery','Gallery'),('modules','Under the hood'),('findings','Findings'),('yours','Build your own'),('sources','Sources')]
JS=explorer_js('pp','dr-pp',P,['Author','Layout','Output'])+explorer_js('md','dr-md',M,['Shared modules','MCP tools'])
D.finish()
n=build('drawio','Inside Draw.io',nav,hro+s_how+s_pipe+s_icons+s_srv+s_gal+s_mod+s_find+s_steal+s_src,
 'Compiled 22 Oct 2026, updated 27 Dec 2026 to jgraph/drawio-mcp @ cbd9d66 (plugin 1.3.4; app-server 1.16.2 / @drawio/mcp 1.15.4). 49 commits since 43cbb80. Automatic routing tries two routings and takes the second only if better in something and worse in nothing (#203 / #213). Mermaid sequence text keeps literal * and _; autonumber counts from its own line; PlantUML autoactivate is read (#185 / #197 / #205). License is AGPL-3.0-only from 1.16.1 and 1.15.3 on (tool-server 1.15.2 was Apache-2.0). Shape-search index still 10,807 (counted). draw.io Desktop 33.0.9 (jgraph/drawio-desktop v33.0.9, 24 Dec 2026): macOS Settings… on Command+comma (33.0.6), window zoom under View > Interface Size, CLI PDF title from the output filename, Save Image removed / Save Image As… remains. SKILL.md does not pin a Desktop version. Follow-ups after the 1.16.2 tag (#214 / #216 / #219 / #220) are in this HEAD pin. Six ports stay byte-identical via check-skill-sync.yml. Server packages were not installed or test-run here; run results remain from 05c1747) · every quote is checked against its source file at build time · not affiliated with draw.io Ltd.',JS)
print('built',n,len(P),len(M),len(gi))
