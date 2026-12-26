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
s_new=MOBILE_CSS+sec('new','What Changed At 990fab9','Nuxt UI 4.13, RSC Floor, Search Fixes','Upstream 0e3b53b → 990fab9 (plugin still 2.15.0), 26 Dec 2026. 36 repo commits, 11 touching this skill. Every command below was run against an isolated scratch clone at 990fab9.',
 table(['Change','What it means for you','Seen on the box'],[
  ['Nuxt UI guidance for 4.13.3','Every <code>nuxt-ui.csv</code> row (92) and <code>STACK_CURRENT_APPLICABILITY</code> now say <code>nuxt-ui 4.13.3</code>. <code>catalog-summary.json</code> <code>stackGuidelines</code> 1346 → 1355.','<code>"chart donut" --stack nuxt-ui</code> still ranks "Feed UChart donut one row per slice" first. Every row <code>Applies To: nuxt-ui 4.13.3</code> (was 4.12.0 at 0e3b53b).'],
  ['React Server Components security floor','The React stack row now treats 19.2.9+ or 19.3.1+ as the floor (and names 19.0.9 / 19.1.10).','<code>"RSC security" --stack react</code> → "Require React 19.2.9+ or 19.3.1+ for RSC security", CVE-2026-126187. At 0e3b53b the same query said 19.2.1+.'],
  ['Shorthand hex colours match palette roles',Q('CSS shorthand: #abc means #aabbcc.',CR),'<code>"#fff" --domain color</code> at 0e3b53b: <b>0 results</b>. At 990fab9: SaaS (General), Micro SaaS, E-commerce (<code>#FFFFFF</code> on Card / On Primary / On Destructive). <code>"#abc"</code> is still 0 on the shipped palettes (no <code>#AABBCC</code>). Unittest <code>test_shorthand_hex_matches_the_expanded_palette_color</code> passed.'],
  ['Store queries rank E-commerce, not Pharmacy','Pharmacy dropped the generic keyword <code>store</code>; E-commerce gained <code>e-store</code> and <code>in-store</code>. The Chinese alias for 电商 no longer fires inside 供电商 (power supplier).','<code>"store" --domain product</code> at 0e3b53b: Pharmacy/Drug Store only. At 990fab9: E-commerce, then Pharmacy, then E-commerce Luxury. <code>"online store"</code> → E-commerce. <code>"drug store"</code> → Pharmacy. <code>"供电商"</code> at 0e3b53b: E-commerce. At 990fab9: 0 results. <code>"电商"</code> still E-commerce.'],
  ['Missing data files fail loudly',Q('Missing or unreadable data files must not look like a successful (but degraded) recommendation, so both text and --json modes fail loudly.',SR),'Deleted <code>ux-guidelines.csv</code> then <code>"focus ring" --domain ux</code>: at 0e3b53b printed <code>Error: File not found: …/ux-guidelines.csv</code> and <b>exit 0</b>. At 990fab9: same Error on stderr, empty stdout, <b>exit 1</b>. <code>--json</code> also exit 1. Missing <code>stacks/react.csv</code>: exit 1, <code>Error: Stack file not found: …/react.csv</code>.'],
  ['Non-ASCII persist names stay distinct',Q('so non-ASCII names stay distinct',DS)+'. '+Q('Slugs longer than MAX_SLUG_LENGTH bytes are cut and end with a short hash of the full slug, so long names still map to distinct, writable paths.',DS),'<code>-p "电商平台"</code> and <code>-p "銀行アプリ"</code> <code>--persist</code> at 0e3b53b both wrote <code>design-system/default/MASTER.md</code>. At 990fab9: <code>design-system/电商平台/MASTER.md</code> and <code>design-system/銀行アプリ/MASTER.md</code>. Unittest <code>test_non_ascii_projects_get_separate_folders</code> passed.'],
  ['Query Contract: domain, then stack, for a component bug',Q('For a component bug in a known stack, run the `--domain` search from item 2 first, then `--stack` for implementation details.',SK),'SKILL.md item 3 and the skill-content template both carry that sentence. Direct call of <code>test_component_bug_in_known_stack_runs_domain_first</code> passed (pytest-style file; unittest discover does not collect it).']])+
 notes([('What this bump did not change','Plugin version is still 2.15.0. Catalog counts otherwise match 0e3b53b: 80 searchable styles (51 active), 194 palettes, 141 UX guidelines, 20 GSAP presets, 23 stacks. The other 25 repo commits in the range touch CLI, brand, design, design-system, ui-styling, gallery, and stack, not this lookup. Also in the 11 skill commits: three.js pointer-to-NDC snippets now subtract the canvas offset (<code>"pointer NDC" --stack threejs</code>); design-system honours an explicit Chinese script subtag before the region; README adds global Windsurf (<code>~/.codeium/windsurf/skills/</code>) and OpenCode (<code>~/.config/opencode/skills/</code>) install paths. The 0e3b53b notes still hold: <code>--rtl=full</code> on <code>"dashboard" --domain style</code> returns Bento Box Grid; <code>"loja virtual"</code> → E-commerce; <code>--page</code> still '+Q('--page requires --persist',SR)+'.')])+
 '<div class="sec-head" style="margin-top:1.75rem"><div class="eyebrow">Still In 2.15.0</div><h2>Apple Native, RTL</h2><p>These shipped earlier (9a3f14f → b7d5353) and are still current. Re-checked at 990fab9, 26 Dec 2026.</p></div>'+
 table(['Change','What it means for you','Seen on the box'],[
  ['<b>Apple Native Experience</b> style (row 90, <code>apple-native-experience</code>)','A platform style for apps that should feel like iOS / iPadOS / macOS: system type, semantic adaptive colours, 44px targets. It explicitly does not require Liquid Glass or blur.','<code>"apple native" --domain style -n 1</code> → Status active, Type Platform/System, <code>rtl_level: full</code>'],
  ['Style count 80 searchable, 51 active','9 more rows are deprecated and stay out of search.','<code>catalog-summary.json</code>: total 89, searchable 80, active 51'],
  ['<code>--rtl</code> / <code>--rtl=LEVEL</code>','<code>rtl_level</code> on every style and product: <b>full</b>, <b>partial</b>, <b>caveats</b>. Bare <code>--rtl</code> keeps all three levels and just shows the column; <code>--rtl=full</code> keeps only rows that mirror without rework. '+Q('the filter runs before max_results truncation, so a narrow level cannot mask matching rows.',CR),'Active styles: 36 full, 9 partial, 6 caveats. Products: 70 full, 93 partial, 31 caveats (194 product rows).']])+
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
python3 $S "chart donut" --stack nuxt-ui                        # Nuxt UI 4.13.3 rows
python3 $S "RSC security" --stack react                         # RSC floor 19.2.9 / 19.3.1
python3 $S "#fff" --domain color                                # shorthand hex → #FFFFFF palettes
python3 $S "store" --domain product                             # E-commerce (was Pharmacy)''')+
 notes([('persist is cautious',Q('If `design-system/<project-slug>/MASTER.md` already exists, `--persist` **skips writing and leaves it untouched** unless you also pass `--force`',SK)+'.'),('Python only','No dependencies. Try <code>python3</code> if <code>python</code> is missing.')]))
s_find=sec('findings','Findings','The Data Repeats The Tells The Builders Ban','Inter, logo-wall, and stack-count checks: scratch clone at 990fab9, 26 Dec 2026. All three gaps still hold. The SKILL.md RTL example still returns Bento Box Grid.',
 verdict([('Gap','Inter first','The top typography hit for "developer tool docs dark" was still Inter for everything (Modern Dark Cinema). Impeccable flags that as <code>overused-font</code>.'),
  ('Gap','Marketing pattern for a dashboard','<code>--design-system</code> for "internal analytics dashboard" still returned an "Enterprise Gateway" pattern with a Client Logos section. Hallmark\'s Floor forbids logo walls.'),
  ('Gap','22 vs 23 stacks','<code>catalog-summary.json</code> and the 23 stack CSVs (including <code>pyside6-qss.csv</code>) agree with SKILL.md and plugin.json ('+Q('and 23 stacks',PJ)+'). skill.json still says '+Q('across 22 tech stacks.',SJ)+' marketplace.json still says '+Q('22 stack guidelines',MP)+'. README still heads the list as '+Q('22 Tech Stacks',RD)+'. SKILL.md\'s Available stacks line still lists 22 names and omits <code>pyside6-qss</code>.'),
  ('Copy','Good as a checklist','The UX and accessibility domains give useful, outcome-phrased rules. Use them as a second opinion under a builder.')]))
s_rule=one_builder('UI/UX Pro Max is <b>not a builder</b>, so it can sit next to any one of them as a lookup. The rule is about builders: Impeccable, Hallmark or Taste Skill, one per project.')
s_next=sec('next','Sources','Repo And Site','',srcs([D.L(SK,'SKILL.md'),D.L(RD,'README.md'),'<a href="https://uupm.cc">uupm.cc</a>']+NEXT_COMMON))
nav=[('top','Overview'),('when','Search or hand off'),('new','What changed at 990fab9'),('commands','Commands'),('findings','Findings'),('one-builder','Pick one builder'),('next','Sources')]
D.finish()
print('built',build(SLUG,'nextlevelbuilder/ui-ux-pro-max',nav,hro+s_when+s_new+s_cmd+s_find+s_rule+s_next,foot(D,' · updated 26 Dec 2026'),''))
