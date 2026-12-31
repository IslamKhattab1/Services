# Services storefront

Bilingual (Arabic first, English under `/en/`) storefront for Islam Khattab's data services.
Static HTML, no framework, no runtime dependency: open `index.html` or serve the folder.

## Pages

- `index.html` — services index: hero, the four track-record figures, five service cards, what comes with every package, the five steps, payment terms, reviews, FAQ.
- `service-<slug>.html` — one page per service (`excel`, `powerbi`, `looker`, `cleaning`, `analysis`), laid out as a marketplace listing: summary, fit, what you receive, technical details, three packages, five add-ons, steps, FAQ, reviews, sticky order card.
- `en/…` — the same pages in English.
- `404.html`, `robots.txt`.

## Editing

Content lives in `content.py`; `python3 build.py` rewrites every page. Do not edit the generated
HTML by hand, the next build overwrites it.

## Order flow

No payment gateway. The package radios and add-on checkboxes update the summary and two links:
a prefilled WhatsApp message to the owner and the same message as an email. Payment terms are
stated in words (50% upfront, balance on delivery); no account number, IBAN, bank detail or
PayPal address appears anywhere in this repository, and payment instructions are sent privately.

## Where the content comes from

Every figure, price, package, add-on, review and FAQ answer is taken from the live Portfolio
site (`data/packages.json`, `data/stats.json`, `data/reviews.json`, `services.html`, `start.html`)
and, for the English renderings of the reviews, from the live Profile site. Brand colours,
fonts and the type scale follow the Profile site: navy `#2B2D42`, accent `#F8F32B`, muted
`#5C6378` in light mode, Inter and IBM Plex Sans Arabic self-hosted under `assets/fonts/`.
No freelance-marketplace name or link appears on the site.
