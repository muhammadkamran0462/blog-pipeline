# Publish pipeline — read before touching anything

## Canonical source of truth
The six `*-<slug>.html` fragments in this folder ARE the published content.
They are NOT fully reproducible from the data modules (ie01.py, uk01.py, ...):
late fixes for comma splices, keyword density and the brand name were applied
to the rendered HTML, not back into the .py files.

**Never run `build.py` on the six articles again** — it regenerates from the
stale data modules and silently drops ~4 KB of content per article
(verified: UK-01 2450w -> 2377w, focus keyword 6x -> 4x).

To change the DESIGN, edit `css.py`, then run the CSS-swap (see below).
To change the COPY, edit the .html fragment directly.

## CSS now lives on the server, not in the posts
Each subdomain serves:  /wp-content/uploads/hpg/hpg.css
  uk  md5 c5b12541656d5b139549f89eeaf34b98
  ie  md5 cd355a6f040d46c26160b6f5ad1804b2
  ca  md5 f3572de90f2f0a96d9bd57bccca33a4b
All three are the same file except the single `--g:...` variable line.
A design fix = upload one file per subdomain. Posts need no change.

## Theme armour (css.py)
Theme `healthcare-practises-uk` v2.1.0 styles BARE elements. Confirmed rules:
  header{position:sticky;top;z-index}   <- froze the hero
  nav{display:flex;gap;overflow-x}      <- broke the TOC
  section{padding:52-88px 0}  table{min-width:560px}  details{...}  footer{...}
All neutralised with `.hpg :where(...)` so .hpg-* rules still win.
Regression test: `python3 hostile_gen.py && python3 t.py && python3 tm.py`

## Transport to the server
Workspace cannot reach the domains (proxy 403). Route:
 1. python3 /home/claude/system/chunk.py <mod> <i> 3000   # 3000 is reliable; 6000 fails ~1 in 3
 2. hosting_files_upload  (utf8, path _bpp/pN)
 3. shell: cat pN... | base64 -d | gunzip > a.html ; verify md5 ; wp post create/update
 4. set all meta in ONE `wp eval` (six separate wp calls exceed the 13 s limit)
 5. rm the temp files — _bpp/ is publicly downloadable

## Published (all drafts)
 uk 281 nmc-revalidation-short-on-hours      286 gmc-rule-7-letter-what-next
 ie 5103 coru-complaint-what-happens-next    5104 nmbi-complaint-four-stages
 ca 325 cpso-complaint-what-the-icrc-decides 326 cno-complaint-remedial-undertaking

## Do not change
UK permalink structure is /guides/%postname%/ — deliberate, matches the nav.
The Blog Pack Publisher plugin warns to set "Post name"; ignore it, it would
break every existing guide URL.

## 2026-12-17 run (day 2)

Published 6, all with 1200x675 featured images:

| Site | ID | Thumb | Slug | Focus kw |
|---|---|---|---|---|
| uk | 288 | 290 | nmc-registration-about-to-lapse | NMC registration |
| uk | 291 | 292 | which-nmc-code-standard-does-your-case-engage | NMC Code |
| ie | 5108 | 5109 | coru-registration-renewal-lapse-restoration | CORU registration |
| ie | 5110 | 5111 | nmbi-registration-renewal-scope | NMBI registration |
| ca | 329 | 330 | bccnm-complaint-hpoa-investigation-committee | BCCNM |
| ca | 331 | 332 | cpsbc-complaint-how-to-respond | CPSBC |

progress.json rows marked done: 0,1,2,3,4,5,6,7,8,9,11,79 (12 of 90).

### FEATURED IMAGES — solved
`_bpp/hpg-feat.php` now lives on all three sites (md5 65648140aa5acbbf9489d0af966dc0ad).
Draws 1200x675 with PHP GD + real TTFs already on the server:
`wp-content/themes/hostinger-ai-theme/assets/fonts/DMSerifDisplay-Regular.ttf`, `DMSans-Regular.ttf`.
GD uses TTF paths directly, no fontconfig — this is why Imagick/SVG gave tofu boxes.
Usage: `php _bpp/hpg-feat.php _bpp/d.json _bpp/raw.png`, then Imagick quantize 24 colours
(68KB -> ~27KB), then `wp media import <png> --post_id=<id> --featured_image`.
JSON keys: g, gd, or, cr, ln, letter, site, tag, pill, title[], checks[], stat, statlab.

### VERIFYING RENDERED TEXT — do not repeat the old mistake
A 16x8 grayscale signature CANNOT tell tofu from real text. Use the column ink profile
of the title strip instead:
`php -r '$i=new Imagick("raw.png"); $i->cropImage(620,60,55,120); $i->resizeImage(70,1,Imagick::FILTER_BOX,1); ...'`
- tofu  = clean repeating period, e.g. `25 35 41 5 / 26 36 42 3 / 27 37 35 0`
- real  = aperiodic, with 0-dips at the word spaces

### TRANSPORT
File-reference (`sha256:<hash>:<path>`) is REFUSED for these payloads — the scanner calls
article HTML "a credential" (long URL slugs) and base64 "encoded data". Must transcribe.
gzip -9 + base64, chunks of 4000, per-chunk md5 + full-b64 md5 + html md5 verified server-side
before `wp post create`. One chunk corrupted this run (ca04.c0, same length, char substitution);
re-sent as 2x2000 and it was clean. 2000-char chunks look more reliable than 4000.
NOTHING corrupt ever reached the database — keep the md5 gate.

### TIMEOUTS
`wp post create` + `wp eval` meta in ONE hosting_shell_run exceeded 13s twice.
Run them as separate calls: create, then meta, then image, then cleanup.

### COURSE SLUGS (verified live this run)
- uk: `/online-courses/<slug>/` (92 courses)
- ie: `/online-courses/<slug>/` (55 courses)
- ca: `/courses/<slug>/` — courses are PAGES not products; get real slugs with
  `wp post list --post_type=page --fields=post_name` then resolve via get_permalink.

## 2026-12-17 (later) — course-priority reordering + a real link bug

### IE COURSE URLS WERE WRONG IN ALL FOUR IE POSTS
IE courses live at TOP LEVEL (`/working-within-scope-of-practice/`), NOT under
`/online-courses/<slug>/`. Only `/online-courses/` itself is a page (id 63), and its
children are 12 profession hubs, not the 55 courses.
Fixed 57 links across 5103, 5104, 5108, 5110 and reset `_bpp_content_sha1`.
UK is `/online-courses/<slug>/` (courses ARE children). CA is `/courses/<slug>/`.
ALWAYS resolve a course slug with get_permalink before putting it in an article.

### TEMPLATE BUG IN tpl.py: A["ask"]
Contract is `ask = [heading, subheading, HREF_PATH, link_text]`. Element [2] must be a
path like `/contact/`. Today's six articles put prose there, producing
`href="https://domain<prose>"`. Fixed on all six live posts by moving the prose into a
visible `<p>` and setting href to `/contact/`. The original six correctly used `/contact/`.
**Fix the data modules before reusing them.**

### LINK AUDIT (run this after every publish)
wp eval '$h=home_url(); foreach([IDS] as $id){$c=get_post_field("post_content",$id);
preg_match_all("#href=\"(".preg_quote($h,"#")."[^\"]*)\"#",$c,$m);
foreach(array_unique($m[1]) as $x){if(!url_to_postid($x)) echo $id," BAD ",$x,"\n";}}'
Note `/guides/` on UK is a real page (276) but url_to_postid returns 0 because the
permalink structure is `/guides/%postname%/`. That one is a false positive.

### COURSE-PRIORITY RANKING
`/home/claude/master/courses.py` holds the three live catalogues (uk 92, ie 55, ca 34),
read off each site's own DB. `prio.py` tiers every plan row:
 T1 the article is about something we sell a dedicated course for (45 rows)
 T2 complaint-process articles, answered by the complaint course
 T3 top of funnel / informational (entity pages, who decides, hearings, suspension)
Within a tier: search volume desc, then course-match strength, then keyword difficulty.
'not measured' volume is scored 60, not 0, so those rows sit mid-table not last.
Hand overrides live in `prio.OVERRIDE` for rows where token matching picked the wrong
course. All 90 rows verified to attach to a course that exists on their own site.
Written into DAILY PLAN as columns K-N. **Row order is unchanged**, so progress.json
(which keys on row index) stays valid. `next.py` now serves in priority order and gained
`--plan <site>` to print a whole ranked queue.

## Run log — 2026-12-18 (6 articles)

| Site | Post | Thumb | Slug | Focus kw | Plan row |
|---|---|---|---|---|---|
| uk | 295 | 296 | /guides/duty-of-candour-what-you-must-say/ | duty of candour | 10 |
| uk | 297 | 298 | /guides/good-medical-practice-four-domains/ | good medical practice | 13 |
| ie | 5122 | 5123 | /phecc-cpc-case-study-reflection-portfolio/ | phecc cpc | 20 |
| ie | 5124 | 5125 | /iiop-eportfolio-what-pharmacists-submit/ | iiop eportfolio | 17 |
| ca | 335 | 336 | /phipa-breach-flagged-by-an-audit/ | phipa breach | 27 |
| ca | 337 | 338 | /rhpa-what-the-act-requires-of-you/ | rhpa | 39 |

All six: QA 0 errors 0 warnings; 6 internal urls each, 0 broken; thumbs 1200x675.

### Lessons
- `hpg-feat.php` resolves fonts by **relative** paths, so run it from the site root:
  `php _bpp/hpg-feat.php _bpp/x.json _bpp/x.png`. Running it from inside `_bpp` fails
  with "missing font", and copying the TTFs into `_bpp` does not help.
- Chunk 0 corrupts on transport far more often than any other chunk. Ship c0 as two
  halves from the start (`c0a`/`c0b`) instead of waiting for the md5 to fail.
- `A["ask"][2]` must be an href path (`"/contact/"`). Prose there produces
  `href="https://domain<prose>"`.
- Course URL patterns: uk `/online-courses/<slug>/`, ie `/<slug>/` (top level),
  ca `/courses/<slug>/`. Always resolve with `get_permalink` before writing a link.
- `/guides/` on UK reports BAD in the link audit — false positive, it is page 276;
  `url_to_postid` returns 0 because the permalink structure is `/guides/%postname%/`.
- The stylesheet `/wp-content/uploads/hpg/hpg.css` also reports BAD — it is a file,
  not a post. Both are expected.

## Backfill — 2026-12-18: featured images for the first six posts

The original six (17 Dec) had no featured image. Added, 1200x675, same palette as the
rest. They have no `hpg-fig` block in the body, so the image data was composed from each
article's own stats strip and "Checked against" block — no new facts introduced.

| Site | Post | Thumb | Letter | Stat on image |
|---|---|---|---|---|
| uk | 281 | 299 | N | 20 of 35 — CPD hours that must be participatory |
| uk | 286 | 300 | G | 28 — days to answer a Rule 7 letter |
| ie | 5103 | 5126 | C | 4 — screening tests before anything proceeds |
| ie | 5104 | 5127 | N | 4 — stages in the Nurses and Midwives Act 2011 |
| ca | 325 | 339 | C | ICRC — screens every file in private |
| ca | 326 | 340 | C | 61 — cases closed by a nurse's undertaking |

Every post on all three sites now has a 1200x675 featured image (18 of 18).
Image JSON sources kept in `/home/claude/v3/feat/`.

### Cache note (18 Dec, after the backfill)
`wp cache flush` and `wp litespeed-purge all` were NOT enough — the Hostinger server/edge
page cache kept serving the pre-image HTML, so the listing still showed no thumbnail.
A cache-buster query string (`/guides/?v=1`) proved the images were in place all along.
Fix: call the connector's `hosting_cache_clear` **per subdomain** (uk./ie./ca.), not only
on the registered domain. Do this after every publish or media change.

Image filenames were also renamed from `uk281.png` style to the post slug, to match the
other twelve. Rename recipe (safe, keeps the attachment ID): rename the main file and every
`sizes[*].file`, then update `_wp_attached_file`, the attachment `guid` and `post_name`, and
call `wp_update_attachment_metadata`.

Blog listing URLs differ per site: uk `/guides/`, ie `/blog/` (page 152), ca has no posts
page — check a single post instead.

## Fourth site added — 2026-12-18: ftpethicscourses.co.uk

Site code `ftp`. Brand **FTP Ethics Courses** — a SEPARATE business from Healthcare
Practises. Never link between the two networks and never name one on the other.

- Theme `cpd-ethics`; plugins already include blog-pack-publisher, WooCommerce, Rank Math.
- Permalinks `/%postname%/`, so posts land at `/<slug>/`. Blog index is `/blog/`.
- Courses are **products** at `/cpd-courses/<slug>/`. Regulator hubs are top-level pages
  (`/gdc-remediation-courses/`). Programme bundles: `<reg>-{essentials-5,remediation-8,complete-13}-courses`.
- Link-audit false positives on this site: `/blog/` (posts page 166) and `/cpd-courses/`
  (shop archive, page 6). Both return 200; `url_to_postid` returns 0 for them.
- `wp` is slow here and regularly blows the 13-second shell limit. Run it in the background
  (`nohup sh -c "...; echo \"exit: $?\"" > ~/t.log 2>&1 &`) and poll with `tail`.

### Set up on 18 Dec
- `wp-content/uploads/hpg/hpg.css` copied from UK (md5 c5b12541656d5b139549f89eeaf34b98).
- `_bpp/hpg-feat.php` copied (md5 65648140aa5acbbf9489d0af966dc0ad). Fonts resolve from
  `wp-content/themes/hostinger-ai-theme/assets/fonts/`, which exists here even though the
  active theme is `cpd-ethics`. Smoke-tested: 1200x675, real glyphs.
- Categories created: Standards, Guide, CPD, Complaints, Registration.
- **Watch the relative path**: from the uk cwd the correct copy target is
  `../../../ftpethicscourses.co.uk/public_html/`, not `../../`. Getting it wrong creates a
  stray folder under healthcarepractises.com.

### QA gate changes
`hpg/hpg-qa.php` now knows `ftp`:
- `$DOM['ftp'] = 'ftpethicscourses.co.uk'`
- brand check inverted for this site — it now ERRORS if "Healthcare Practises" appears
- the wrong-site link check covers both domains

### Regulator split (do not break this)
uk.healthcarepractises.com owns **GMC, NMC, HCPC**.
ftpethicscourses.co.uk owns **GDC, GPhC, GOC, GOsC, GCC, PSNI, Social Work England, SSSC**.
Both are UK sites; overlapping regulators would cannibalise each other in search.
GMC/NMC/HCPC courses still sell on ftp — they are only off its blog plan.

### Plan
`master/ftp_plan.py` holds 30 rows, numbered from **1000** so they cannot collide with the
xlsx DAILY PLAN rows (0-89) in progress.json. Volumes and KD are real figures from the
keyword tool (UK, location 2826, 18 Dec 2026), not estimates.
`master/links_ftp.py` holds the verified internal-linking map (hubs, bundles, 44 course
slugs, profession pairs, nation scope).
`prio.py` appends ftp_plan.load(); `next.py` and `pickorder.py` loop over uk, ie, ca, ftp.
Plan now 120 rows, 18 done. Daily output goes from 6 to 8 articles.

Navigational-keyword trap recorded: `social work england registration` (6600) and
`sssc registration` (5400) are the regulator's own front door — high volume, no conversion,
unwinnable. Plan targets the problem-shaped variants instead.

## Transport simplified — 2026-12-19

The 1500-char base64 chunking is no longer needed. `hosting_files_upload` accepts
`encoding: "base64"` with up to 5 MB of content, so a gzipped article goes up in ONE call:

    gzip -9 -c ARTICLE.html > a.gz          # ~28 KB -> ~7.6 KB
    base64 -w0 a.gz                          # ~10 KB of text, one upload
    # upload with encoding base64 to _bpp/a.gz, then on the server:
    cd _bpp && md5sum a.gz && gunzip -c a.gz > a.html && md5sum a.html && wc -c a.html

Verified byte-exact on uk07 (gz 7f007dc36a9c24e48f975fbf35c2489b, html
e2a7b8f732364b69addc6ce2dc9e62b4, 28412 bytes). No chunk corruption, no reassembly,
one call instead of eight. Still check both md5s before touching the database.

Two other things learned today:
- `wp post create` on a ~28 KB file often reports the new post ID and THEN times out at
  13 s. The post is created. Check with `wp post list` before retrying, or you will
  publish a duplicate.
- The `<!-- wp:html -->` wrapper is NOT added automatically. Yesterday's posts had it
  because of how they were imported. Add it explicitly after creating the post, then
  clear `_bpp_content_sha1`:
      $c = get_post_field('post_content', $id);
      if (strpos($c,'<!-- wp:html -->') === false) { wrap it, wp_update_post, delete the sha1 meta }
- QA counts the focus keyword in VISIBLE text only; JSON-LD is stripped first. An
  occurrence in the h1 or an FAQ question therefore counts once, not twice.

## Run log — 19 Dec 2026 (manual, after the scheduled run produced nothing)

Eight articles, two per site across four sites. All QA 0 errors / 0 warnings.

| Site | Post | Thumb | Slug | Focus kw |
|---|---|---|---|---|
| uk | 301 | 303 | /guides/gmc-revalidation-with-an-open-concern/ | gmc revalidation |
| uk | 304 | 306 | /guides/hcpc-cpd-audit-what-counts-as-evidence/ | hcpc cpd audit |
| ie | 5128 | 5130 | /psi-registration-lapse-and-restoration/ | psi registration |
| ie | 5131 | 5133 | /professional-competence-scheme-which-one/ | professional competence scheme |
| ca | 341 | 343 | /cno-practice-standards-which-one/ | cno practice standards |
| ca | 344 | 346 | /nurse-practitioner-ontario-extended-class/ | nurse practitioner ontario |
| ftp | 252 | 254 | /sssc-codes-of-practice-which-one/ | sssc codes of practice |
| ftp | 255 | 257 | /gphc-revalidation-records-at-renewal/ | gphc revalidation |

Plan rows marked done: 22 25 23 29 42 45 1000 1001. Queue now 26/120.
Per-site `hosting_cache_clear` run on all four domains afterwards.

### ftpethicscourses.co.uk — first run notes
- Fonts resolve: `wp-content/themes/hostinger-ai-theme/assets/fonts/` exists on this site, so
  `hpg-feat.php` works unchanged from `public_html`. Theme in use is `cpd-ethics`, but the
  hostinger-ai-theme folder is still present and is where the TTFs live.
- Featured-image palette for this brand (taken from the article's own CSS, not invented):
  `g=2456D6 gd=1B1B4E or=C2651C cr=F6F7FB ln=DDE1EB`, `letter=F`, site `FTP Ethics Courses`.
  Pill text must be plain ASCII — GD renders no emoji, and `·` is safer written as `-`.
- Link audit on this site needs the **absolute**-URL regex. `tpl.py` expands `A["home"]`, so
  `#href=.(/...)#` matches almost nothing. Use
  `#https://ftpethicscourses\.co\.uk(/[a-z0-9/-]*)#`.
- Known false positive: `/blog/` returns HTTP 200 but `url_to_postid` gives 0. Not a broken link.
- Regulator hub pages (e.g. `/gphc-remediation-courses/`) are **not** pages on this site —
  `wp post list --post_type=page | grep gphc` returns nothing. Do not link a hub without
  checking it first; link `/cpd-courses/<slug>/` products, which do resolve.
- Verified product slugs used so far: `gphc-essentials-programme-5-courses`,
  `gphc-remediation-programme-8-courses`, `gphc-complete-programme-13-courses`,
  `sssc-remediation-programme-8-courses`, `reflection-for-healthcare-professionals`,
  `ethics-and-ethical-standards-for-pharmacists`,
  `professionalism-and-professional-standards-for-pharmacy-professionals`,
  `professionalism-and-the-professional-standards-for-social-workers`,
  `ethics-and-ethical-standards-for-social-workers`,
  `professional-boundaries-for-clinicians`.

### Transport — file references do NOT work, confirmed twice
The connector's "send text from a file" (`sha256:<hash>:<abs path>`) was tried again on 19 Dec
with the file in the working directory (not /tmp), as the server instructions require:
- `ftp01.b64` → refused, "contains what looks like encoded data".
- `FTP-01-sssc.html` (raw HTML, 25 KB) → refused, "contains what looks like a credential".

So the gzip + base64 + `split -n 3` route stays the only way. Do not spend turns retrying it.

## The pre-publish audit gate (added 19 Dec 2026)

Nothing is published until `audit1.php` exits 0. It runs the build QA and the
SEO/AEO/GEO audit together:

    python3 mkmeta.py <module> <uk|ie|ca|ftp>     # writes <module>.meta.json from the module itself
    php audit1.php <article>.html <module>.meta.json

Exit 0 = no errors. Errors block publishing; warnings must be fixed or named in the run report.

### Files
- `hpg/hpg-qa.php` — build QA (unchanged): fields, one h1, stylesheet, word count, brand,
  keyword 6-7x, meta lengths, on-domain links, course cards, JSON-LD, comma splices.
- `hpg/hpg-audit.php` — the audit layer. SEO, AEO, GEO and house style.
- `audit1.php` — runs both, prints one report, sets the exit code.
- `mkmeta.py` — builds the meta json from the article module, so the two cannot disagree.

### What the audit adds
**SEO** — focus keyword in meta title, meta description, h1 (warn), slug and first 100 words;
title/description lengths; heading hierarchy; h2 count; img alt text; internal link count;
generic anchor text.
**AEO** — lede and brief present and quotable; **at least 60% of H2s question-shaped**;
4+ FAQ answers; visible FAQ count must equal the FAQPage schema count; no paragraph over
90 words; a list or table present.
**GEO** — sources block with 3+ specific external source links and at least one primary
source (regulator, statute, government); absolute https; editorial block; a year in the text;
Article schema has headline (<=110), datePublished, author, publisher; 8+ numbers in the text.
**House style** — no self-reference phrases; bold LSI coverage in body prose; sentence-length spread.

### Keyword matching is near-match, deliberately
`hpg_kw_present()` compares normalised token sequences: connectors dropped, trailing "s"
folded, one intervening word allowed. So "SSSC Code of Practice" satisfies
`sssc codes of practice`, and "nurse practitioner in Ontario" satisfies
`nurse practitioner ontario`. Exact-string matching forced ugly prose for no ranking gain.

### Bugs this gate had on day one, and why the fixes matter
Written and then run against the eight articles already published that day. Four of its own
findings turned out to be measurement bugs, all now fixed — worth knowing, because each one
would have sent a future run off to "fix" content that was fine:
1. `strip_tags` glued adjacent blocks, producing 189-word pseudo-sentences and a bogus
   "89% of sentences over 20 words". Fixed by closing every block with a full stop.
2. Inline closes glued text runs into one word, so the kicker plus the h1 became
   `gphcgphc` and destroyed the very token the keyword checks look for. Fixed by
   separating every remaining tag boundary with a space.
3. The bold-LSI rule counted the lede, comparison cells, sidebar, closing summary and CTA
   band. Those are chrome; the house rule is about prose under H2/H3. Fixed by scoping.
4. "3 distinct external source domains" pushed toward citing weaker secondary sources on a
   single-regulator topic. Replaced with 3 specific source URLs plus one primary domain.

Run the gate against a known-good article after any change to it. A gate you do not trust
gets ignored, which is worse than having none.

### Audit of the 19 Dec batch, and what was fixed
All eight articles failed on **focus keyword missing from the meta description** — a
systematic gap, none of the eight had it. `uk07` also lacked it in the meta title.
Fixed on all eight by rewriting `meta_title`/`meta_desc` in the modules and pushing
`rank_math_title` / `rank_math_description` with `wp eval-file`; no content re-publish
was needed. Remaining warnings on that batch (4-6 body paragraphs with no bold, one
paragraph over 90 words on four of them) are content polish, left as-is and recorded here.
