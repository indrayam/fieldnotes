from common import *
SLUG='nextlevelbuilder-ui-ux-pro-max'; D=repo(SLUG,'UIUXPROMAX_SRC'); Q=D.Q
RD='README.md'; SK='.claude/skills/ui-ux-pro-max/SKILL.md'
DS='.claude/skills/ui-ux-pro-max/scripts/design_system.py'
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
s_new=MOBILE_CSS+sec('new','What Changed At d638695','Search Notes, Negated Dark Mode, Preview Fonts, Docs','Upstream d13dcbe → d638695 (plugin still 2.15.0), 12 Dec 2026. 15 repo commits, 6 touching this skill. Every command below was run against an isolated scratch clone at d638695. The Field Notes page had been pinned at 9a3f14f; catalog counts below were already true at d13dcbe.',
 table(['Change','What it means for you','Seen on the box'],[
  ['<code>--max-results</code> / <code>--full</code> in <code>--design-system</code> mode','Those flags still do nothing in design-system mode, but the CLI now says so on stderr instead of dropping them silently.','<code>"internal analytics" --design-system -n 5</code> prints <code>note: --max-results is ignored in --design-system mode; it only applies to --domain and --stack searches</code>. Same wording for <code>--full</code>. Exit 0, stdout unchanged.'],
  ['<b>without dark mode</b> is not a dark request','A query that negates dark mode no longer matches the dark-mode keywords. '+Q('Drop "without dark mode"-style phrases so they do not read as a dark request.',DS),'<code>"banking app without dark mode" --design-system --json</code> → <code>color_mode</code> light, background <code>#F8FAFC</code>. Unittest <code>test_negated_dark_request_is_not_a_dark_request</code> passed.'],
  ['Python 3.9 annotation','<code>_light_mode_search_query</code> now returns <code>Optional[str]</code> instead of <code>str | None</code>, so the script imports on 3.9 without postponed annotations.','AST unittest <code>test_runtime_scripts_avoid_unguarded_pep604_union_annotations</code> passed at d638695. Not run under Python 3.9 itself.'],
  ['Preview font-family allowlist','<code>preview.py</code> <code>_css_font</code> keeps letters, digits, spaces and hyphens and strips the rest, so a hostile font name cannot close the <code>&lt;style&gt;</code> block.','Unittest <code>test_hostile_font_name_cannot_close_style_block</code> passed: one <code>&lt;/style&gt;</code>, no injected <code>&lt;script&gt;</code>.'],
  ['Docs: TOCs, SKILL.md links, search conditions','<code>quick-reference.md</code> and <code>pro-rules.md</code> gained Contents lists. Step 3 in SKILL.md now says when to run a focused domain search. Two Jetpack Compose docs URLs in <code>jetpack-compose.csv</code> were updated.','SKILL.md: '+Q("Run focused domain searches when Step 2's design system lacks component-level UX, accessibility, icon, chart, font, or motion details (or skip Step 2 for an isolated component or UI bug):",SK)+' Rows 31 and 37 of <code>jetpack-compose.csv</code> now point at <code>layouts/intrinsic-measurements</code> and <code>tooling/previews</code> under <code>developer.android.com/develop/ui/compose/</code>.']])+
 notes([('What this bump did not change','Plugin version is still 2.15.0. <code>catalog-summary.json</code> is unchanged from d13dcbe: 80 searchable styles (51 active), 194 palettes, 141 UX guidelines, 20 GSAP presets, 23 stacks. The other 9 repo commits in the range touch CLI, brand, ui-styling, design-system slide search, and translations, not this skill.')])+
 '<div class="sec-head" style="margin-top:1.75rem"><div class="eyebrow">Still In 2.15.0</div><h2>Apple Native, RTL, Nuxt UI 4.12</h2><p>These shipped earlier (9a3f14f → b7d5353) and are still current. Re-checked at d638695, 12 Dec 2026.</p></div>'+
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
python3 $S "internal analytics" --design-system -n 5             # -n ignored; stderr note
python3 $S "apple native" --domain style -n 1                   # shipped in 2.15.0
python3 $S "admin dashboard data" --domain style --rtl=full     # RTL filter, style/product only
python3 $S "chart donut" --stack nuxt-ui                        # Nuxt UI 4.12 rows''')+
 notes([('persist is cautious',Q('If `design-system/<project-slug>/MASTER.md` already exists, `--persist` **skips writing and leaves it untouched** unless you also pass `--force`',SK)+'.'),('Python only','No dependencies. Try <code>python3</code> if <code>python</code> is missing.')]))
s_find=sec('findings','Findings','The Data Repeats The Tells The Builders Ban','Inter, logo-wall, and RTL checks: scratch clone at d638695, 12 Dec 2026.',
 verdict([('Gap','Inter first','The top typography hit for "developer tool docs dark" was still Inter for everything. Impeccable flags that as <code>overused-font</code>.'),
  ('Gap','Marketing pattern for a dashboard','<code>--design-system</code> for "internal analytics dashboard" still returned an "Enterprise Gateway" pattern with a Client Logos section. Hallmark\'s Floor forbids logo walls.'),
  ('Gap','The RTL example in SKILL.md comes back empty','At d638695 the documented example <code>"dashboard" --domain style --rtl=full</code> still returned <b>0 results</b>. Plain <code>"dashboard" --domain style</code> now ranks Data-Dense Dashboard first (<code>rtl_level: partial</code>) then Bento Box Grid (<code>rtl_level: full</code>). A more specific query (<code>"admin dashboard data"</code>) still returns full rows (Shopify Polaris, then Bento Box Grid). If <code>--rtl=full</code> is empty, retry with more terms before deciding nothing fits.'),
  ('Copy','Good as a checklist','The UX and accessibility domains give useful, outcome-phrased rules. Use them as a second opinion under a builder.')]))
s_rule=one_builder('UI/UX Pro Max is <b>not a builder</b>, so it can sit next to any one of them as a lookup. The rule is about builders: Impeccable, Hallmark or Taste Skill, one per project.')
s_next=sec('next','Sources','Repo And Site','',srcs([D.L(SK,'SKILL.md'),D.L(RD,'README.md'),'<a href="https://uupm.cc">uupm.cc</a>']+NEXT_COMMON))
nav=[('top','Overview'),('when','Search or hand off'),('new','What changed at d638695'),('commands','Commands'),('findings','Findings'),('one-builder','Pick one builder'),('next','Sources')]
D.finish()
print('built',build(SLUG,'nextlevelbuilder/ui-ux-pro-max',nav,hro+s_when+s_new+s_cmd+s_find+s_rule+s_next,foot(D,' · updated 12 Dec 2026'),''))
