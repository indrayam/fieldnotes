from common import *
SLUG='nextlevelbuilder-ui-ux-pro-max'; D=repo(SLUG,'UIUXPROMAX_SRC'); Q=D.Q
RD='README.md'; SK='.claude/skills/ui-ux-pro-max/SKILL.md'
DS='.claude/skills/ui-ux-pro-max/scripts/design_system.py'
CR='.claude/skills/ui-ux-pro-max/scripts/core.py'
SR='.claude/skills/ui-ux-pro-max/scripts/search.py'
PJ='.claude-plugin/plugin.json'; MP='.claude-plugin/marketplace.json'; SJ='skill.json'
hro=hero('Design Skills · nextlevelbuilder/ui-ux-pro-max','nextlevelbuilder/ui-ux-pro-max',17,
 'A <mark>searchable design reference</mark>, not a page builder.',
 Q('Searchable local UI/UX guidance: 80 searchable styles (51 active), 194 product palettes and exact reasoning profiles, 74 font pairings, 141 UX guidelines, 105 curated icons, 20 GSAP presets, 25 chart types, and 23 technology stacks.',SK),
 [(D.pin,'commit pinned'),('2.15.0','plugin version'),('80','styles (51 active)'),('194','palettes'),('141','UX guidelines')],
 [('Use it for','One answer to a narrow question: a palette for a fintech app, a chart type, an a11y rule, a GSAP preset.'),('Not for','Building or restyling a page. Use Impeccable or Hallmark for that.')])
s_when=sec('when','Search Or Hand Off','Ask It A Question; Let A Builder Build','',
 table(['You need','Do this','Why'],[
  ['A rule for one bug (focus ring, touch target, chip wrap)','<code>search.py "focus not obscured" --domain ux</code>','Small, cited answer; no taste involved'],
  ['A chart type or palette idea','<code>--domain chart</code> / <code>--domain color</code>','Lookup data, cheap to check'],
  ['Stack-specific detail','<code>--stack html-tailwind</code>','Separate from the design decision'],
  ['A style or product type that must work right-to-left','<code>--domain style --rtl=full</code>','Filters on the <code>rtl_level</code> column; style and product only'],
  ['A new landing or marketing page','Hand off to <a href="/nutlope-hallmark/">Hallmark</a>','Its Floor bans logo walls and eyebrows that this data suggests'],
  ['An app, dashboard or existing screen','Hand off to <a href="/pbakaus-impeccable/">Impeccable</a>','PRODUCT.md / DESIGN.md plus a detector'],
  ['A whole design system','Builder\'s own system (<code>/impeccable document</code>)','<code>--design-system</code> output is generic, see below']])+
 notes([('Its own rule',Q('Build each query around **one dominant intent**, using **2–5 meaningful terms** and one useful constraint such as product, platform, or interaction.',SK)),('Its own skip list',Q('Skip it for pure backend logic, API/database design, non-visual performance work, infrastructure/DevOps, or non-visual scripts',SK)+'.')]))
MOBILE_CSS=('<style>'
 'main,section,.code,.tablewrap{min-width:0;max-width:100%}'
 '.code{overflow:hidden}.code pre{overflow-x:auto;-webkit-overflow-scrolling:touch;white-space:pre}'
 '#new h2,#new .sec-head p{overflow-wrap:break-word;word-break:normal;hyphens:manual}'
 '@media (max-width:640px){'
 '#new .tablewrap{overflow-x:visible}'
 '#new table.dense,#new table.dense tbody,#new table.dense tr,#new table.dense td{display:block;width:100%}'
 '#new table.dense thead{display:none}'
 '#new table.dense tr{padding:10px 12px;border-bottom:1px solid var(--line)}'
 '#new table.dense td{border:0;padding:4px 0;overflow-wrap:break-word;word-break:normal}'
 '#new table.dense td::before{display:block;font-size:.7rem;text-transform:uppercase;letter-spacing:.04em;opacity:.7;margin-bottom:2px}'
 '#new table.dense td:nth-child(1)::before{content:"Change"}'
 '#new table.dense td:nth-child(2)::before{content:"What it means for you"}'
 '#new table.dense td:nth-child(3)::before{content:"Seen on the box"}'
 '#new table.dense td code{overflow-wrap:anywhere}'
 '}</style>')
s_new=MOBILE_CSS+sec('new','What Changed At 0e3b53b','RTL Hits, pt-BR Aliases, Persist Guards, Docs','Upstream d638695 → 0e3b53b (plugin still 2.15.0), 19 Dec 2026. 19 repo commits, 9 touching this skill. Every command below was run against an isolated scratch clone at 0e3b53b. Catalog counts below were already true at d638695.',
 table(['Change','What it means for you','Seen on the box'],[
  ['<code>--rtl=full</code> no longer empties a matching search',Q('the filter runs before max_results truncation, so a narrow level cannot mask matching rows.',CR)+' The SKILL.md example is usable again.','<code>"dashboard" --domain style --rtl=full</code> at d638695: <b>0 results</b>. At 0e3b53b: 1 row, Bento Box Grid (<code>rtl_level: full</code>). Plain <code>"dashboard" --domain style</code> still ranks Data-Dense Dashboard first (<code>partial</code>) then Bento Box Grid.'],
  ['Brazilian Portuguese search aliases',Q('Brazilian Portuguese product/UI aliases. Accented and unaccented spellings',CR)+' '+Q('are both listed, since many users type without accents.',CR)+' 113 alias keys from <code>loja virtual</code> through <code>minimalista</code>.','<code>"loja virtual" --domain product</code> → E-commerce (0 results at d638695). <code>"clínica veterinária"</code> and unaccented <code>"clinica veterinaria"</code> → Veterinary Clinic. <code>"escritório de advocacia"</code> → Legal Services.'],
  ['Equally specific style identities stay ambiguous','A query that names two styles of the same specificity no longer collapses to one identity.','At d638695, <code>"glassmorphism neumorphism" --domain style</code> returned only Neumorphism. At 0e3b53b it returns Glassmorphism, Neumorphism, then Soft UI Evolution. Unittest <code>test_two_equally_specific_styles_are_ambiguous</code> passed.'],
  ['File-write flags need <code>--persist</code> or <code>--preview</code>','<code>--output-dir</code> and <code>--force</code> no longer sit silently on a print-only <code>--design-system</code> run. '+Q('--page requires --persist',SR)+'.','<code>"internal analytics" --design-system --output-dir /tmp</code> exits 2: <code>--output-dir requires --persist or --preview</code>. Same for <code>--force</code>. <code>--page checkout</code> without <code>--persist</code> exits 2 even with <code>--preview</code>.'],
  ['Long <code>--persist</code> names stay writable',Q('Slugs longer than MAX_SLUG_LENGTH are cut and end with a short hash of the full slug, so long names still map to distinct, writable paths.',DS)+' Cap is 80 characters.','<code>-p "Project "×40 --page "Checkout page "×30 --persist</code> wrote <code>…/project-…-27c84057/MASTER.md</code> and a page file whose stem is 80 characters. Exit 0.'],
  ['Preview locale tags','<code>--lang ar_EG</code> (underscore or surrounding space) is normalised to a BCP 47 tag before it is written on <code>&lt;html&gt;</code>.','<code>"banking app" --design-system --preview --lang ar_EG</code> and <code>--lang " ar-EG "</code> both wrote <code>&lt;html lang="ar-EG" dir="rtl"&gt;</code>.'],
  ['Docs: SwiftUI, three.js, Spectrum 2','Dead Apple and three.js manual URLs in the stack CSVs, plus the Spectrum 2 provenance host.','<code>swiftui.csv</code> rows 3 and 30 now point at <code>view/body-8kl5o</code> and <code>view/task(name:priority:file:line:_:)</code>. <code>threejs.csv</code> rows 5, 40, 51 now use <code>https://threejs.org/manual/#installation</code> and <code>#color-management</code>. Spectrum 2 provenance: <code>https://spectrum.adobe.com/</code>.']])+
 notes([('What this bump did not change','Plugin version is still 2.15.0. <code>catalog-summary.json</code> is unchanged from d638695: 80 searchable styles (51 active), 194 palettes, 141 UX guidelines, 20 GSAP presets, 23 stacks. The other 10 repo commits in the range touch CLI, brand, design, ui-styling, stack audit, and the separate design-system skill, not this lookup. The d638695 notes still hold: <code>-n</code> / <code>--full</code> in <code>--design-system</code> print a stderr ignore note; <code>"banking app without dark mode" --design-system --json</code> → <code>color_mode</code> light, background <code>#F8FAFC</code>.')])+
 '<div class="sec-head" style="margin-top:1.75rem"><div class="eyebrow">Still In 2.15.0</div><h2>Apple Native, RTL, Nuxt UI 4.12</h2><p>These shipped earlier (9a3f14f → b7d5353) and are still current. Re-checked at 0e3b53b, 19 Dec 2026.</p></div>'+
 table(['Change','What it means for you','Seen on the box'],[
  ['<b>Apple Native Experience</b> style (row 90, <code>apple-native-experience</code>)','A platform style for apps that should feel like iOS / iPadOS / macOS: system type, semantic adaptive colours, 44px targets. It explicitly does not require Liquid Glass or blur.','<code>"apple native" --domain style -n 1</code> → Status active, Type Platform/System, <code>rtl_level: full</code>'],
  ['Style count 80 searchable, 51 active','9 more rows are deprecated and stay out of search.','<code>catalog-summary.json</code>: total 89, searchable 80, active 51'],
  ['<code>--rtl</code> / <code>--rtl=LEVEL</code>','<code>rtl_level</code> on every style and product: <b>full</b>, <b>partial</b>, <b>caveats</b>. Bare <code>--rtl</code> keeps all three levels and just shows the column; <code>--rtl=full</code> keeps only rows that mirror without rework.','Active styles: 36 full, 9 partial, 6 caveats. Products: 70 full, 93 partial, 31 caveats (194 product rows).'],
  ['Nuxt UI pinned to 4.12.0','UChart (categories, colours, donut data), UApp auto locale with @nuxtjs/i18n, UCheckboxGroup max, UFileUpload reject, and a 4.11.3 security-upgrade note.','<code>"chart donut" --stack nuxt-ui</code> → "Feed UChart donut one row per slice". Every row still <code>Applies To: nuxt-ui 4.12.0</code>.']])+
 notes([('Its own RTL rule',Q('`caveats` means the style or product encodes reading direction — say so before recommending it, and propose a mirrorable alternative when the user needs a strict RTL build.',SK)),
  ('Where --rtl is refused','Only with <code>--domain style</code> or <code>product</code>. With <code>--domain ux</code>, <code>--stack</code> or <code>--design-system</code> the CLI exits with a usage error, e.g. <code>--rtl is not supported with --design-system; run a separate --domain style or --domain product query</code>.'),
  ('Apple Native, shown','No gallery here: the row ships text tokens, not renders. Its own variables: <code>--font-body: system-ui</code>, <code>--radius-control: 10px</code>, <code>--touch-target: 44px</code>, <code>--motion-duration: 150-300ms</code>.')]))
s_cmd=sec('commands','Commands','Install Once, Then Call search.py','',
 code('''npm install -g ui-ux-pro-max-cli && uipro init --ai cursor     # or claude, codex ...
# Claude Code plugin instead:
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill

S=~/.claude/skills/ui-ux-pro-max/scripts/search.py              # path differs per harness
python3 $S "error summary validation" --domain ux
python3 $S "fintech dashboard" --domain color -n 3
python3 $S "badge chip overflow nowrap" --stack html-tailwind
python3 $S "internal analytics" --design-system -p Acme          # prints; add --persist to write
python3 $S "internal analytics" --design-system --output-dir /tmp  # errors without --persist/--preview
python3 $S "internal analytics" --design-system -n 5             # -n ignored; stderr note
python3 $S "apple native" --domain style -n 1                   # shipped in 2.15.0
python3 $S "dashboard" --domain style --rtl=full                # SKILL.md example; 1 full row
python3 $S "loja virtual" --domain product                      # pt-BR alias → E-commerce
python3 $S "chart donut" --stack nuxt-ui                        # Nuxt UI 4.12 rows''')+
 notes([('persist is cautious',Q('If `design-system/<project-slug>/MASTER.md` already exists, `--persist` **skips writing and leaves it untouched** unless you also pass `--force`',SK)+'.'),('Python only','No dependencies. Try <code>python3</code> if <code>python</code> is missing.')]))
s_find=sec('findings','Findings','The Data Repeats The Tells The Builders Ban','Inter, logo-wall, and stack-count checks: scratch clone at 0e3b53b, 19 Dec 2026. The SKILL.md RTL example that returned 0 results at d638695 now returns Bento Box Grid.',
 verdict([('Gap','Inter first','The top typography hit for "developer tool docs dark" was still Inter for everything (Modern Dark Cinema). Impeccable flags that as <code>overused-font</code>.'),
  ('Gap','Marketing pattern for a dashboard','<code>--design-system</code> for "internal analytics dashboard" still returned an "Enterprise Gateway" pattern with a Client Logos section. Hallmark\'s Floor forbids logo walls.'),
  ('Gap','22 vs 23 stacks','<code>catalog-summary.json</code> and the 23 stack CSVs (including <code>pyside6-qss.csv</code>) agree with SKILL.md and plugin.json ('+Q('and 23 stacks',PJ)+'). skill.json still says '+Q('across 22 tech stacks.',SJ)+' marketplace.json still says '+Q('22 stack guidelines',MP)+'. README still heads the list as '+Q('22 Tech Stacks',RD)+'. SKILL.md\'s Available stacks line still lists 22 names and omits <code>pyside6-qss</code>.'),
  ('Copy','Good as a checklist','The UX and accessibility domains give useful, outcome-phrased rules. Use them as a second opinion under a builder.')]))
s_rule=one_builder('UI/UX Pro Max is <b>not a builder</b>, so it can sit next to any one of them as a lookup. The rule is about builders: Impeccable, Hallmark or Taste Skill, one per project.')
s_next=sec('next','Sources','Repo And Site','',srcs([D.L(SK,'SKILL.md'),D.L(RD,'README.md'),'<a href="https://uupm.cc">uupm.cc</a>']+NEXT_COMMON))
nav=[('top','Overview'),('when','Search or hand off'),('new','What changed at 0e3b53b'),('commands','Commands'),('findings','Findings'),('one-builder','Pick one builder'),('next','Sources')]
D.finish()
print('built',build(SLUG,'nextlevelbuilder/ui-ux-pro-max',nav,hro+s_when+s_new+s_cmd+s_find+s_rule+s_next,foot(D,' · updated 19 Dec 2026'),''))
