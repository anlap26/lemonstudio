# Pava, Hen & Rooster

English site for Anna's peafowl yard in Cyprus: what birds can eat, how long eggs take, and what to do with a chick. Static HTML, CSS, and plain JavaScript. GitHub Pages publishes the repository root. The domain is in `CNAME`.

The previous site is preserved on the branch `studio-site-archive`. To put that version back at the domain, merge that branch into `main` again.

## Run it locally

```bash
python3 -m http.server 8765
```

Open `http://127.0.0.1:8765/`. The food checker and the incubation calculator run in the browser. They do not send anything until a mailing endpoint is set.

## Pages

- `/` home, with the yard videos
- `/feeding/` food checker
- `/incubation/` hatch calculator and the email form
- `/guides/` bird care guides, and eight articles under that hub
- `/sanctuary/` the rescue and sanctuary story, with the fundraiser link, the About gallery, and links to the guides
- `/about/`, `/privacy/`, `/affiliates/`
- `404.html` for unknown addresses
- Older addresses (`/ru/`, `/el/`, `/thanks/`, `/demos/*`, and the first Russian slugs such as `/kormlenie/` and `/voprosy/…`) redirect with a meta refresh and a canonical link to the English page

## Videos

Anna's clips are vertical, 540×960, muted H.264, fast start. The list is `data/videos.json`, `data/about-gallery.json`.

| File | Use |
| --- | --- |
| `assets/video/hero-1.mp4` and `assets/video/posters/hero-1.jpg` | Home, first clip |
| `assets/video/hero-2.mp4` and `assets/video/posters/hero-2.jpg` | Home, and the feeding-page background |
| `assets/video/hero-3.mp4` and `assets/video/posters/hero-3.jpg` | Home |
| `assets/video/hero-4.mp4` and `assets/video/posters/hero-4.jpg` | Home |
| `assets/video/incubation-bg.mp4` and `assets/video/posters/incubation-bg.jpg` | Incubation calculator video card |

The About page gallery is listed in `data/about-gallery.json`. To add a photo or video later, put the compressed file in `assets/video/gallery/` or `assets/img/gallery/` and append an item to that file (type, src, poster for videos, width, height, alt, and caption). The page reads the list in order.

Home plays a clip nearly to the end, then crossfades. On a wide screen the full portrait frame stays sharp and the sides are a blurred copy. On a phone the clip is full bleed. Posters are real images with width and height so the layout does not jump. Video files load after the first paint.

A new clip should be about 5 to 15 seconds, 9:16, around 540 px wide, silent, with a similar start and end if it will loop. Keep the file names.

```bash
ffmpeg -y -i input.mp4 -vf "scale=540:-2,fps=30" -t 15 -an \
  -c:v libx264 -preset fast -crf 28 -pix_fmt yuv420p -movflags +faststart \
  assets/video/hero-1.mp4

ffmpeg -y -i assets/video/hero-1.mp4 -ss 00:00:01 -vframes 1 -q:v 3 \
  assets/video/posters/hero-1.jpg
```

Change `hero-1` to `hero-2`, `hero-3`, or `hero-4`. Point `feeding-bg` in `data/videos.json` at a new file when there is a clip that should live only on the feeding page.

## Email

The form appears after a calculation. It sends name, email, species, and dates only when `mailing.endpoint` in `js/config.js` is set. Until then it says the list is not connected and sends nothing.

- `data/emails/chicken.json` — 21 days, each letter written
- `data/emails/peafowl.json` — 28 days, each letter written
- other species are assembled from stages in `data/incubation.json`

Do not put API keys in `js/config.js`. Use a public form URL.

| `mailing.provider` | Body |
| --- | --- |
| `formspree`, or empty while an endpoint is set | form fields |
| `brevo`, `mailerlite`, `apps-script`, `json` | JSON |

Formspree example: `provider: "formspree"`, `endpoint: "https://formspree.io/f/xxxxxxxx"`. Allow this site's domain in the form settings.

Google Apps Script: deploy a web app that anyone can call, and let that script read the JSON and send mail. `provider: "apps-script"`, `endpoint` ending in `/exec`.

Fields: `form`, `email`, `name`, `speciesId`, `speciesName`, `startDate`, `hatchDate`, `days`, `page`.

## Ads

In `js/config.js`, set `adsense.client` (`ca-pub-…`) and `adsense.slots` (`home-inline`, `sidebar`, `article`, `feeding-inline`, `incubator-inline`). The ad script does not load before that. Prefer normal in-grid units. Skip Auto ads that pin banners over the article.

Temu cards are the `PARTNER_LINK_SLOT` comments. Replace those `href`s with product links.

## Search

Each guide targets a specific query, with a title, H1, description, canonical URL, Open Graph and Twitter image, and visible FAQ answers that match FAQPage schema. Guides also carry Article and BreadcrumbList. Steps that are real procedures carry HowTo. The checker and the calculator are WebApplication. The site identifies Pava, Hen & Rooster as the publisher and Anna as the author, with the social profiles she actually uses. No vet license or other credential is invented.

`sitemap.xml` lists the English URLs with `lastmod`. `robots.txt` points at it. After a successful Pages deploy, the workflow submits those URLs to IndexNow using the key file already in the repo root.

### Google Search Console

IndexNow does not replace Search Console. For `lemonstudiocy.com`:

1. Open [Google Search Console](https://search.google.com/search-console) and add a property.
2. For the whole domain, choose the **Domain** property `lemonstudiocy.com`. Google then shows a TXT record. Add that TXT record at the DNS host for the domain (the same place that points the domain at GitHub Pages). Domain properties cannot be verified with an HTML file.
3. If DNS is not available, add a **URL-prefix** property for `https://lemonstudiocy.com/` instead. Google will offer an HTML file or a meta tag. Put that exact file in the repository root, or the meta tag in the home page, and deploy. Do not invent the code. Google issues it.
4. After verification, submit `https://lemonstudiocy.com/sitemap.xml`.
5. Use URL inspection on the home page, `/feeding/`, `/incubation/`, and `/guides/` if you want those recrawled before the sitemap cycle.

## Files

`css/style.css`, `js/config.js`, `js/site.js`, `js/videos.js`, `js/food-model.js`, `js/food-page.js`, `js/incubator-model.js`, `js/incubator-page.js`, `js/subscribe.js`, `js/ads.js`, `data/videos.json`, `data/foods.json`, `data/incubation.json`, `data/emails/`, `assets/video/`, `assets/og/`, `CNAME`, the IndexNow key file, `.github/workflows/pages.yml`.

## Sharing and social previews

- **Share bar.** Every guide, the incubation calculator, the food checker, and the sanctuary page carry a "Share This Guide or Save for Later" bar: Pinterest, Facebook, Reddit, X, Copy Link, and the phone's share sheet when the browser supports it. The network links are plain `<a href>` elements with UTM tags, so they work without JavaScript. `js/share-bar.js` only adds the "Copied!" state and the native share button. Space for every control is reserved in the HTML, so nothing moves when the script loads.
- **Add the bar to a new page.** Copy the `<section class="share-bar" data-share-bar ...>` block from any guide, change the page URL, title, and the Pinterest image name, and add the page to `SHARE_PAGES` in `tools/check_site.py`.
- **Preview images.** `assets/og/<slug>.jpg` is 1200 x 630 for Open Graph and X cards. `assets/pin/<slug>.jpg` is 1000 x 1500 for Pinterest. Both are built from real photos and video frames in `tools/social-src/` by `tools/make_social_images.py` (needs Pillow). The older `.png` previews stay in place for links that were already shared.
- **Meta tags.** Every page has `og:title`, `og:description`, `og:image` (with type, size, and alt text), `og:url`, `og:type`, `og:site_name`, and the matching `twitter:` tags with `summary_large_image`. Images carry `data-pin-description`.
- **Copy for posting.** `docs/DISTRIBUTION-PACK.md` has ten Pinterest pins, five community posts, and five Quora answers.

## Checks

```bash
python3 tools/check_site.py
```

Standard library only. It checks the meta tags and preview image sizes, JSON-LD parsing, internal links, the sitemap, the share bar on the pages that need it, the reserved ad-slot height, and that no page uses a banned word or non-English letters. The same script runs on every pull request in `tools/ci/check.yml.example` (copy it to `.github/workflows/check.yml` to turn it on).


## Related pages

Food guides get a «Related guides» (or the matching language heading) block from `tools/build_pages.py`. Static topic guides under `/guides/` are updated by `python3 tools/inject_related.py` (also run at the end of `build_pages.py`). Re-run those after a daily bird-guide batch: `python3 tools/build_pages.py --no-images`.

## Trust pages, robots meta and sitemap dates (Dec 2026)

- `/contact/`, `/terms/`, `/editorial-policy/` are written by `python3 tools/build_trust_pages.py` (texts inside the script, signed "Editorial team").
- `python3 tools/site_trust.py` is idempotent: it adds the Contact / Terms / Editorial policy links to every footer and `<meta name="robots" content="index, follow, max-image-preview:large">` to every indexable page. Run it after any generator.
- `python3 tools/sitemap_lastmod.py` sets each sitemap `<lastmod>` to the day the page's main text really changed (from git history; related-page blocks, head and footer are ignored), adds hreflang en + x-default to single-language entries and lists the trust pages. Run it after any generator that touches `sitemap.xml`.
- Changed German food texts: add the food to `UPDATED` in `tools/build_pages.py` so `dateModified` moves, then `python3 tools/build_pages.py de --no-images`.
