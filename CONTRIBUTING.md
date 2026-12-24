# Contributing

Thanks for wanting to help. Vestige is small on purpose: one HTML file, no build tools, no frameworks, no database of anyone's data.

## What's where

| Path | What it is |
| --- | --- |
| `site/index.html` | **The whole app**: markup, styles and script in one self-contained file |
| `site/sw.js` | The offline worker. It caches the app so it opens without internet |
| `site/manifest.webmanifest`, `site/icon-*.png` | What makes Vestige installable, plus its icons |
| `site/_headers` | Security headers for the hosting (no framing, no sniffing, strict referrer) |
| `relay/` | The optional sync relay (a Cloudflare Worker). It stores only locked copies |
| `tools/build.py` | Refreshes the app's security stamp. **Run it after every edit to `site/index.html`** |
| `docs/` | The user guide |
| `.github/workflows/` | Automatic deploys |

## Making a change to the app

1. Edit `site/index.html`.
2. Run:
   ```
   python3 tools/build.py
   ```
   The page's Content-Security-Policy only allows the app's own script, matched by its SHA-256 hash. If you skip this step, the app shows a blank page. The script also updates the build stamp the app uses to tell people a new version is ready.
3. Test it. Open the file through a local web server rather than by double-clicking, so the service worker and storage behave like the real site:
   ```
   cd site && python3 -m http.server 8080
   ```
   Then open <http://localhost:8080>. **Test on a phone-sized window too.** Mobile is the main way people use Vestige. Check that nothing scrolls sideways.
4. If you change cached files or ship a release, bump `CACHE` in `site/sw.js` (for example, `vestige-0-9-1` → `vestige-0-9-2`) so phones pick up the new version.

## How deploys work

Pushing to `main` deploys automatically through GitHub Actions:

- A change under `site/` publishes the app to Cloudflare Pages (`deploy-site.yml`). It first runs `python3 tools/build.py --check` and refuses to publish a stale security stamp.
- A change under `relay/` publishes the relay (`deploy-relay.yml`).

Both use two repository secrets, `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`. Secrets live only in GitHub's settings and never in the code. Either workflow can also be run by hand from the **Actions** tab.

## Ground rules

- **Data stays on the device.** No analytics, no third-party scripts, no fonts or images loaded from other sites, and no network calls except the optional ones listed in [Data and privacy](docs/data-and-privacy.md).
- **Bank sync stays optional and separate.** It runs on its own server, and the app must work fully without it.
- **New features start in Labs.** Labs (`LAB_FEATURES` / `LAB_GROUPS` in the script) is where experimental features live until they've had a couple of weeks of real use without problems. Keep only a handful in Labs at a time.
- **Plain language.** Labels say what they are ("Bills", "Savings"). Write for someone who isn't a finance person.
- **Save files must keep opening.** Files saved by every earlier version have to keep loading. If you change the data shape, add to `migrate()` and `pkgShape()` rather than breaking old files.
- **Never** commit secrets, tokens, account IDs, personal data or real bank files.

## The phone design is locked

The owner approved the phone design on Dec 22, 2026, and its latest change on Dec 23, 2026 (the commit in `LOCK`). Don't change how any page looks or moves at 860 pixels wide or less unless the owner asks for it. After every change to `site/`, run `python3 tools/qa/phone_lock.py`. It compares each phone page with the locked version and fails if one looks different. When a new phone design is approved, set `LOCK` in that file to its commit.

## No gaps on computers

Parts that sit side by side must end level on every page, with any amount of data. `lvPage` in `site/index.html` does this after every render, so don't add spacing fixes to single pages. After a layout change, run `python3 tools/qa/gap_check.py`. It also runs on every push.

## Releases

**One version per day, at most.** Small updates used to get their own number, which buried the ones that mattered.

- **First release of the day:** bump `APP_VERSION` and `APP_BUILD`, rename `CACHE` in `site/sw.js`, add one entry to `PATCH_NOTES`, and add a section to `CHANGELOG.md`.
- **Anything else that day:** keep the version. Bump only `APP_BUILD` and the build number at the end of `CACHE` (for example, `vestige-0-9-62-b5075`), and add to that day's entry. Phones still pick up the change, because updates are found by the build stamp.
- **Work on the test link** goes in the top `PATCH_NOTES` entry, marked `"wait": true`, as part of the same change. It shows as "Testing now". `APP_VERSION` stays put until it goes live. Then remove `wait`, set the date, and do the first-release steps above. The live deploy refuses an entry that still has it.
- **Patch notes are only for changes to the app and its features.** Leave out rewording, the About page, the website and the project itself. If that's all that changed, skip the entry.
- **Write the result, not the steps.** If something changed twice in a day, describe how it ended up. Skip fixes to things nobody had seen yet.
- `python3 tools/build.py --check` refuses two `PATCH_NOTES` entries with the same date.

## Reporting bugs

Open an issue with what you did, what you expected, what happened, and your device and browser. Please **don't attach your save file or backup**: they contain your real finances. Security problems go through [SECURITY.md](SECURITY.md) instead.
