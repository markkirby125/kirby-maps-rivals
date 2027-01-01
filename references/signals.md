# Signals (Free-Tools Edition)

One row per check. Keep these exact `key`, `group`, `kind`, `direction`, `effort`, `priority` values so `assets/dashboard-template.html` and reruns stay aligned. Never invent numbers: return `null` with `how_to_check` when a check cannot be verified.

| key | group | kind | direction | effort | priority | Free collection source | how_to_check (when `null`) |
|---|---|---|---|---|---|---|---|
| `main_category` | profile | bool | | now | 1 | Google Maps / browser (`camofox-browser` or `jev-ultrafast-mcp`) | Open the Google Business Profile and read the primary category under the name |
| `extra_categories` | profile | bool | | now | 2 | Google Maps / browser secondary category info if shown, else `null` (Google Maps hides secondary categories publicly without GBP API/tools) | Open the profile in GBP or inspect secondary categories in GBP |
| `rating` | profile | number | higher | time | 3 | Star rating shown on the Google Maps listing (if the user is at 4.8 against 4.9/5.0 rivals, add the 4.8 vs 4.9/5.0 rating-ceiling note in `notes[]`) | Open the profile and read the star rating |
| `reviews_total` | profile | number | higher | time | 4 | Total review count shown next to the rating on Google Maps; also sort Reviews by Newest to log trailing 90-day review velocity in `notes[]` | Open the profile, read total reviews, and sort Reviews by Newest to count the last 90 days |
| `review_topic_service` | profile | number | higher | time | 2 | Google Maps Reviews tab topic chips: pick ONE service topic (a job, e.g. `"blocked drains"`, not `"friendly staff"`) that most rivals have. Put topic in `label`: `Reviews that mention "<topic>"` | Open the Reviews tab and inspect the topic chips above reviews |
| `photos` | profile | number | higher | now | 4 | Photo count shown in Google Maps Photos tab (`null` if Maps shows `"10+"` or omits exact total) | Open the Photos tab on the listing |
| `description_service` | profile | bool | | now | 6 | Google Maps About/Overview description mentions service or city | Open the About tab on the Google Business Profile |
| `hours_listed` | profile | bool | | now | 7 | Google Maps listing shows opening hours | Open the Google Business Profile and check Hours |
| `claimed` | profile | bool | | now | 1 | Google Maps listing: `"Own this business?"` visible = `false`, absent = `true` | Check the listing for `"Own this business?"` |
| `keyword_in_name` | profile | bool | | skip | 9 | Compare listing title with the website logo/brand. Always effort `skip` with action detail `"It breaks Google's guidelines and can get a profile suspended."` | Compare the listing title with the website logo/brand |
| `distance_km` | profile | number | lower | cant | 9 | Haversine distance from `meta.search_point` to listing coordinates (rounded to `0.1`), unit `" km"` (single-point only: log the 13x13 geo-grid proximity-pinch caveat in `notes[]`) | Haversine distance from the search point to the listing coordinates |
| `title_service_place` | site | bool | | now | 2 | Free HTTP fetch (`curl` / Python) or browser on homepage `<title>` (put title in `display`). True when it contains the service AND city/area | View the page title in the browser tab |
| `local_schema` | site | bool | | now | 3 | Free HTTP fetch / browser: JSON-LD or Microdata has `LocalBusiness` or a subtype (`Plumber`, `Dentist`, etc.) | Check the page with Google Rich Results Test |
| `h1_service` | site | bool | | now | 4 | Free HTTP fetch / browser: first `<h1>` on homepage mentions the service | Look at the main heading on the homepage |
| `nap_match` | site | bool | | now | 3 | Free HTTP fetch / browser: phone on page matches listing phone (digits only) and business name appears | Compare the website footer with the Google Business Profile |
| `service_pages` | site | bool | | now | 5 | Free HTTP fetch / browser: site links to 3 or more distinct service pages; also log any visible GBP-service-count vs live-website-page-count gap (e.g. 39 GBP services vs 3 pages) in `notes[]` | Look at the site navigation menu and compare with listed GBP services |
| `area_pages` | site | bool | | time | 6 | Free HTTP fetch / browser: site has pages for suburbs or areas served | Look for an `"Areas we serve"` section or menu |
| `click_to_call` | site | bool | | now | 5 | Free HTTP fetch / browser: page has a `tel:` link | Open the site on a phone and tap the phone number |
| `mobile_speed` | site | number | higher | now | 6 | Free Google PageSpeed Insights API (`https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<URL>&strategy=mobile`): `lighthouseResult.categories.performance.score * 100` (label `"Lighthouse speed score"`, or `null` if rate-limited/unavailable) | Run `pagespeed.web.dev` on the website URL |
| `referring_domains` | offsite | number | higher | time | 3 | User-supplied verified backlink count only (no paid DataForSEO `backlinks_summary` call); otherwise `null` | Check Search Console Links or Ahrefs Webmaster Tools |
| `dir_1` | offsite | bool | | now | 4 | Free web search / browser for first directory in `./directories.md`. Label: `Listed on <directory>` | Search `"<name>" "<city>"` and look for the directory |
| `dir_2` | offsite | bool | | now | 5 | Free web search / browser for second directory in `./directories.md` | Search `"<name>" "<city>"` and look for the directory |
| `dir_3` | offsite | bool | | now | 6 | Free web search / browser for third directory in `./directories.md` | Search `"<name>" "<city>"` and look for the directory |
| `organic_rank` | offsite | number | lower | time | 7 | Free web search / browser Google search for `"<service> <city>"`: organic position of the business's domain (`11` with `display`: `"Not in top 10"` when checked and absent) | Search `"<service> <city>"` on Google and look for the domain position |
| `brand_volume` | offsite | number | higher | time | 8 | User-supplied verified search volume data only (no paid DataForSEO Keyword API); otherwise `null` | Check Google Keyword Planner for exact brand searches |
| `youtube` | social | bool | | time | 8 | Free web search / YouTube search for business name on YouTube (put subscriber count in `display` if visible) | Search the business name on YouTube |
| `instagram_linked` | social | bool | | now | 8 | Free HTTP fetch / browser: site links to an Instagram profile | Look in the site footer for an Instagram link |
| `facebook_linked` | social | bool | | now | 9 | Free HTTP fetch / browser: site links to a Facebook page | Look in the site footer for a Facebook link |
| `chatgpt_recommends` | social | bool | | time | 4 | `null` unless the user provides a verified ChatGPT answer or runs a manual check (no paid scraper) | Ask ChatGPT `"best <service> in <city>"` |

## Cost and Rules

- Set `meta.est_cost_usd` to `0` (DataForSEO spend). Never call paid DataForSEO APIs or MCP endpoints.
- In blueprint mode (no user business), omit `you` values and write `action` only for numbers worth matching (reviews, photos, etc.).
- When a rival's listing could not be matched, all its values are `null`.
- Per `kb_get("seo.local.brick_and_mortar_entity_audit")` and `kb_get("seo.local.gbp_services_and_review_cadence")`, keep Maps visibility and `organic_rank` distinct (never merge them), treat signed-out organic positions past 30 as unobserved (`>30` Dec 16 wall), and log the following in `notes[]` without altering the fixed signal keys above: latest review date (freshness), trailing 90-day review velocity (sorted by Newest, e.g. ~80 vs 1-2; directional single-source), 4.8-star vs 4.9/5.0-star rating ceiling context, GBP-service-count vs live-website-page-count gap (e.g. 39 vs 3; directional single-source), 13x13 geo-grid proximity-pinch caveat (1-1.5 mile single-point skew), lead-gen GBP ineligibility exposure, and inner-page hardcoded tracking-number NAP drift.
