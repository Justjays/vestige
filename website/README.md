# Vestige website

The public website at https://vestige.help: plain HTML and CSS, no build step.

- `index.html`, `about.html`, `privacy.html`, `pricing.html`, `help.html`, `whats-new.html`, `terms.html`
- `trust/` is the Security & privacy directory: `index.html` plus `security`, `bank-sync`, `sync`, `your-data` and `report` pages.
- `site.js` only runs the Menu button on small screens; without it the links stay visible.
- `styles.css` is shared by every page. The header and footer are repeated in each page.
- `images/` holds the app screenshots (taken from the app's sample data) and `og.png`, the picture shown when a link is shared.

Pushing changes here on a `claude/**` branch updates the test link (https://site-test.vestige-5rw.pages.dev).
Merging to `main` updates https://vestige.help. See `.github/workflows/deploy-website.yml`.

Before 1.0: swap the GitHub contact links for a support email, add the Bank Sync price, and have the terms reviewed.
