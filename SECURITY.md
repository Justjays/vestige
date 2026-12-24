# Security

## Status

Vestige is early software, a few weeks old and written largely with AI assistance. It has **not been independently audited**. The protections below describe how it was designed and tested, not a guarantee. If you know this area, a review of `site/index.html` (especially file import, backup restore and sync) or `relay/worker.js` would be hugely appreciated.

## Independent checks

These are outside tools anyone can run against Vestige. They check specific things; none of them is a full audit.

- **securityheaders.com: A+** (Dec 5, 2026). All six security headers are present: Strict-Transport-Security, Content-Security-Policy, Permissions-Policy, Referrer-Policy, X-Content-Type-Options and X-Frame-Options.
- **Mozilla Observatory: A+, 135/100, 12 of 12 tests passed** (Dec 5, 2026).
- **GitHub CodeQL** scans every change and runs weekly. Its first scan (Dec 5, 2026) flagged 16 possible issues, and all were reviewed and fixed the same day:
  - Three were real gaps, each blocked from running script by the Content-Security-Policy: an unvalidated profile color from a save file, two filter dropdowns whose values weren't checked, and an account menu that copied page markup back into the page.
  - The rest were already safe and were rewritten so the scanner can verify them: the HTML-escaping helper, pairing-phrase generation (already unbiased: 248 = 8 × 31), tag stripping in Patch notes search, and the script-tag regex in `tools/build.py`.
- **Private vulnerability reporting** is on (see below).
- **Dependabot** checks the GitHub Actions used to build and deploy Vestige each week and suggests updates. The app itself has no third-party packages to watch.

## Supported versions

Vestige is a web app that updates itself, so only the newest version is supported. The hosted app always runs the latest release, and the app tells you when a new version is ready. If you host your own copy, update it to the newest release before reporting a problem.

| Version | Supported |
| --- | --- |
| Latest release (0.9.x) | Yes |
| Anything older | No, please update first |

## Reporting a problem

If you find a security problem, please **report it privately** rather than in a public issue:

1. Go to this repository's **Security** tab.
2. Click **Report a vulnerability**. This opens a private advisory that only the maintainer can see.

Include what you found, how to reproduce it, and what someone could do with it. You'll get a reply as soon as possible, and credit in the changelog if you'd like it.

Please don't test against other people's sync relays, and never include anyone's real financial data in a report.

## How Vestige protects your data, in plain words

**No database of your data.** Vestige is a static web page. Everything you enter is stored in your browser on your device. There are no Vestige accounts, and no Vestige database to break into.

**The page only runs its own code.** A strict Content-Security-Policy allows only Vestige's single built-in script (matched by its SHA-256 fingerprint). It blocks scripts from anywhere else, blocks the page from being framed by other sites, and blocks forms from posting anywhere. Everything you type is escaped before it's shown, so a booby-trapped bank file or backup can't run code.

**Damaged or tampered files can't break the app.** When you open a save file or backup, Vestige cleans and checks it first. If it doesn't load cleanly, Vestige puts your previous data back and tells you.

**Password-protected save files.** If you set a password on your save file, it's locked with AES-256-GCM, using a key made from your password with PBKDF2 (SHA-256, 250,000 rounds). Without the password, the file can't be opened. There is no password reset, by design.

**Sync is end-to-end encrypted.** When you turn on sync:
- Your 16-character pairing phrase is turned into a key on your device (PBKDF2-SHA-256 with 600,000 rounds, then HKDF). The key is used to lock your data with AES-256-GCM **before it leaves the device**.
- The relay receives only the locked copy, plus a mailbox ID and a separate access code, both also derived from the phrase in a way that can't be reversed. It never sees the phrase, the unlock key or your data.
- The relay only accepts locked Vestige copies, caps each at 20 MB, and holds a limited number of mailboxes, so a stranger who finds a relay address can't read it or fill it with junk.
- Anyone who has your pairing phrase or code could unlock your synced data. Keep it private, and use **Make a new code** if a device is lost.

**Bank sync is optional and separate.** It runs on its own server and uses Plaid. You sign in on Plaid's page, so Vestige never sees your bank login. Transactions and balances pass through and aren't stored. Plaid's access pass is kept encrypted with AES-256-GCM. What it keeps is listed on [vestige.help](https://vestige.help/trust/bank-sync).

**The relay.** Locked copies pass through Vestige's relay by default. It holds only scrambled bytes, and the phrase and key never reach it. If you'd rather not use a shared relay, [run your own](docs/sync.md#run-your-own-relay).

## What's in scope

- `site/` (the app) and `relay/` (the sync relay) in this repository
- The official hosted app

Problems in browsers, Cloudflare itself, or a device that's already compromised are out of scope, but tell us if they affect Vestige users and we'll document a workaround.
