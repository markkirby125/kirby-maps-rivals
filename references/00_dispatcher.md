# Kirby Maps Rivals Dispatcher (Free-Tools Edition)

Compare a local business against the top 3 Google Maps competitors for a search and output a single-file interactive HTML action dashboard (`assets/dashboard-template.html`) using **100% free tools** (zero DataForSEO API spend).

## Reference Files & Sibling Routing

- **Data contract**: [data-schema.md](data-schema.md)
- **Signal definitions**: [signals.md](signals.md)
- **Copy & tone rules**: [wording.md](wording.md)
- **Country directories**: [directories.md](directories.md)
- **Deep GBP & local SEO execution**: when gaps are identified and the user needs full GBP optimization, geogrid plans, review velocity playbooks, or schema implementation, route to [kirby-local-seo](../../kirby-local-seo/SKILL.md).
- **Canonical `agent-kb` ground truth**: `kb_get("seo.local.brick_and_mortar_entity_audit")` (Maps vs Organic Web split columns, GBP review freshness date, lead-gen GBP ineligibility exposure, inner-page NAP/DNI drift, post-Dec 16 `>30` rank wall) and `kb_get("seo.local.gbp_services_and_review_cadence")` (GBP-service-count vs live-page-count gap audit, trailing 90-day review velocity via Newest sort, 4.8-star vs 4.9/5.0-star rating ceiling note, and 13x13 geo-grid proximity-pinch caveat).

## Core Guardrails

1. **Zero DataForSEO Spend**: Never require or invoke DataForSEO MCP/API endpoints. Keep `meta.est_cost_usd` at `0`.
2. **Differences, not causes**: Follow [wording.md](wording.md) strictly. Say `"all three have it, you don't"`, never `"this is why they rank"`. No em dashes anywhere in JSON text or chat summaries.
3. **Never guess**: Any signal that cannot be observed directly via free browser, HTTP fetch, PageSpeed Insights API, or user-supplied data MUST be `null` with `how_to_check` populated (e.g., `referring_domains`, `brand_volume`, `chatgpt_recommends`, `extra_categories` if hidden).
4. **Blueprint mode**: If the user has no business yet, omit the `you` business object and all `you` keys in `signals[].values`, and keep `suburbs` as `[]`.

## 6-Step Workflow

### Step 1: Intake (1 message)
Ask together (only what is missing):
1. **Which rivals?** Either (a) a service + city/suburb (e.g., `"plumber, Melbourne"`), or (b) 3 specific competitors to outrank (named mode).
2. **Their business (optional):** business name, Google Maps link, or website. Omit for blueprint mode.
3. **Current Maps position (optional):** where they appear when searching on their phone (`user_reported_position`, or `null` if unknown).

### Step 2: Top-3 Google Maps Discovery (Free Browser / User Input)
- Use `camofox-browser` or `jev-ultrafast-mcp` to search Google Maps for `"<service> <city>"` (or look up the 3 named rivals), or accept verified Maps details/screenshots supplied by the user.
- If a CAPTCHA or bot gate blocks automated browsing, STOP and ask the user to confirm/paste the top 3 Maps results rather than bypassing gates.
- Record each confirmed business's name, area, rating, reviews, primary category, claimed status, hours, description, photos count (if exact), coordinates (`lat`, `lng`), website URL, and Maps URL.
- **Trailing 90-day review velocity (sort Newest)**: On each business's Reviews tab, sort by **Newest** and count reviews posted in the last 90 days alongside lifetime total (illustrative single-source contrast: ~80 vs 1-2 in 90 days; log in `notes[]`). When the user sits at `4.8` stars behind `4.9` or `5.0` rivals, add a plain-English rating-ceiling note in `notes[]` (differences, not causes: in competitive packs, moving from 4.8 to 4.9 by legitimately disputing policy-violating negatives can close a rating gap faster than adding volume alone).
- Compute `distance_km` from `meta.search_point` using the Haversine formula rounded to `0.1`. Always include a **13x13 geo-grid proximity-pinch caveat** in `notes[]`: a single-point search reflects one coordinate under the 1-1.5 mile proximity pinch, not full-city visibility, so recommend a 13x13 local geo-grid scan tracking Top-3 Visibility % (route to [kirby-local-seo](../../kirby-local-seo/SKILL.md)) for multi-point coverage.
- Optional: if the user requests suburb checks, check their visibility across 3-5 nearby suburbs in Google Maps and populate `suburbs[]`.

### Step 3: Free Website, PageSpeed, Directory & Organic Checks
For each confirmed business with a website URL:
1. **On-page HTML checks & GBP-service-count vs live-page-count gap audit**: Fetch homepage HTML via `curl` / Python (or browser for JS-rendered sites) to verify `title_service_place`, `h1_service`, `nap_match`, `local_schema` (`LocalBusiness` or subtype), `service_pages` (`>= 3`), `area_pages`, `click_to_call` (`tel:`), `instagram_linked`, and `facebook_linked`. Where GBP Services are visible, compare each rival's listed GBP service count against their live dedicated website service page count (illustrative single-source gap: 39 GBP services backed by only 3 broad site pages; log concrete gaps in `notes[]` without altering the fixed signal keys).
2. **Mobile PageSpeed (`mobile_speed`)**: Query Google's free unauthenticated PageSpeed Insights API (`https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<URL>&strategy=mobile`) for `lighthouseResult.categories.performance.score * 100`. If rate-limited or errored, set `null` with `how_to_check`.
3. **Directories & Organic (`dir_1`, `dir_2`, `dir_3`, `organic_rank`, `youtube`)**: Use `search_web` or browser search against the 3 country directories in [directories.md](directories.md), `"<service> <city>"` organic top 10, and YouTube. Keep Google Maps position and `organic_rank` strictly separated (never conflate a Maps win with organic web strength), record each rival's latest review date (freshness) plus any lead-gen GBP suspension exposure or inner-page hardcoded tracking-number NAP drift in `notes[]`, and treat signed-out organic ranks past position 30 as unobserved (`null` / post-Dec 16 `>30` sign-in wall).
4. **User-supplied metrics**: Leave `referring_domains`, `brand_volume`, `chatgpt_recommends`, and hidden `extra_categories` as `null` unless the user supplies verified values (e.g., from Google Search Console, Bing Webmaster Tools, Ahrefs Webmaster Tools, or manual ChatGPT check).

### Step 4: Build JSON Payload
- Produce one JSON object matching [data-schema.md](data-schema.md), [signals.md](signals.md), and [wording.md](wording.md).
- Include plain-English `notes[]` for any missing pack, unverified rival, or skipped check.

### Step 5: Render Single-File HTML Dashboard
Run the deterministic Python builder script (never hand-edit `assets/dashboard-template.html` or embed broken raw JSON):
```bash
python3 scripts/build_dashboard.py <path-to-data.json> [output-html-path]
```
- Default output path: `maps-rivals-<slug>-<YYYY-MM-DD>.html` in the current working directory.
- Share the clickable file link and a concise plain-English summary (top 3 gaps to fix this week, plus a pointer to [kirby-local-seo](../../kirby-local-seo/SKILL.md) if deep GBP work is needed).

### Step 6: Reruns & Progress Diff
If the user supplies an earlier dashboard HTML or JSON file, read its `meta.run_date`, `meta.user_reported_position`, `suburbs`, and `you` signal values into `meta.previous` so the template renders progress since the previous run.
