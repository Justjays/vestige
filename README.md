<p align="center"><img src="docs/images/logo.svg" width="96" height="96" alt="Vestige logo"></p>

<h1 align="center">Vestige</h1>

<p align="center"><b>A free money and life planner that keeps everything on your own device.</b><br>
No account to create, no ads, no tracking.</p>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Vestige-pre--release-2f6fed" alt="Vestige is in pre-release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0-555" alt="License: AGPL-3.0"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/security%20headers-A%2B-2e9e6a" alt="Security headers: A+"></a>
  <a href="SECURITY.md"><img src="https://img.shields.io/badge/CodeQL-weekly%20%2B%20every%20change-555" alt="CodeQL scans every change and weekly"></a>
</p>

<p align="center"><a href="https://app.vestige.help"><b>Open Vestige</b></a> · <a href="https://vestige.help">Website</a> · <a href="docs/getting-started.md">Getting started</a> · <a href="docs/faq.md">FAQ</a> · <a href="CHANGELOG.md">What's new</a></p>

<p align="center"><img src="docs/images/home-desktop.png" width="760" alt="Vestige Home page on a computer, with checking, savings and bills before payday"></p>

> **Status: pre-release.** Vestige is new, built by one person with a lot of help from AI, and it has **not had an independent security review**. It's designed so a bug can't expose anyone else's data (there's no database of everyone's data), but please treat it as early software and keep backups. Security reviews are welcome; see [SECURITY.md](SECURITY.md).

---

## Why it exists

Every good budgeting app I tried started out helpful and then put the features that mattered behind a subscription. The people who need help with money the most are the ones who can least afford another monthly bill. So I built a free one, and then kept going until it covered the rest of everyday life too. The app is free and stays free. Optional extras that cost money to run, like bank sync, will be paid add-ons you never need.

## What's inside

Everything lives in one app and one save file. The sidebar is grouped like this:

**Home**
- **Home:** what's in checking and savings, what's due before payday, what's free to spend, and anything that needs you today.
- **Plans:** one calendar for paydays, bills, to-dos, birthdays and renewals, plus to-dos, trips, dreams and **What if** (see how one plan would touch the rest of your life).
- **Rewind:** the story of your month or year, "on this day", sealed letters to future you, and a Month in Review you can play back.

**Money**
- **Budget:** your month's plan by paycheck, category limits, rollover, and month-by-month history.
- **Transactions:** everything in and out, searchable across every month.
- **Bills:** recurring bills grouped by payday, payment plans, buy now pay later, subscriptions, and money coming back to you.
- **Goals:** savings goals and a debt payoff plan with a date on it.
- **Net worth:** what you own minus what you owe, over time.
- **Reports:** how this month compares, and where your money flows.

**House**
- **Household:** home maintenance, things you own, shared lists and projects.
- **Garage:** your vehicles, with service reminders, costs, specs and receipts.
- **Vault:** important documents and details, locked with a passcode only you know.

**You**
- **Journal:** a daily prompt, mood and sleep, your streak, and patterns over time.
- **Health:** today at a glance, food and recipes, habits, body, sleep, medications and trends.
- **People:** birthdays, keeping in touch, and gift ideas.

**Growth**
- **Career:** credentials to earn, renewals, and dates you can't miss.
- **Learn:** courses, reading, flashcards and study time.
- **Play:** long-grind game goals, your sessions, and what to play next.

Only want some of it? Hide any section in **Settings → Sections**. Nothing you entered is deleted.

## Screenshots

All pictures use Vestige's built-in sample family, not anyone's real data.

<p align="center">
  <img src="docs/images/home-phone.png" width="220" alt="Home on a phone">
  <img src="docs/images/bills-phone.png" width="220" alt="Bills on a phone">
  <img src="docs/images/health-phone.png" width="220" alt="Health Today on a phone">
</p>

<table>
  <tr>
    <td><img src="docs/images/budget-desktop.png" alt="Budget: what's left this month, spent and limit"></td>
    <td><img src="docs/images/plans-desktop.png" alt="Plans: a month calendar with paydays, bills and to-dos"></td>
  </tr>
  <tr>
    <td align="center">Budget</td>
    <td align="center">Plans</td>
  </tr>
  <tr>
    <td><img src="docs/images/health-desktop.png" alt="Health Today: calories, protein, water, habits, sleep and meds"></td>
    <td><img src="docs/images/rewind-desktop.png" alt="Rewind: the story of your month"></td>
  </tr>
  <tr>
    <td align="center">Health</td>
    <td align="center">Rewind</td>
  </tr>
</table>

## Why people use it

- **Free.** Every section is included, with no ads and no tracking.
- **Your bank is optional.** Type things in, import a file from your bank, or use bank sync when it opens up. Everything else works the same either way.
- **Plans around your paychecks.** See which bills each paycheck covers and what's left, including hourly pay with overtime.
- **Your data is in your own files.** Keep a save file or backups and nobody can take your history away, even if this project ended tomorrow.
- **Money and life in one place.** Budget, calendar, meals, habits and the car share one app.
- **Couples and families:** add a partner with their own money and split the bills you share.

## Your privacy, in plain words

- Everything you enter is saved **on your device**, in your browser. There is no Vestige account and no database of what you enter.
- Vestige never sees your bank login. You add transactions yourself, import a file you downloaded from your bank, or use bank sync, where you sign in on Plaid's page.
- Nothing is sent anywhere unless you switch it on:
  - **Sync** between your own devices sends a **locked (encrypted) copy** through Vestige's relay, or one you run yourself. The key to unlock it never leaves your devices.
  - **Bank sync** (optional, in private testing) passes new transactions and balances from Plaid to your device through a small Vestige server. It doesn't store them. It keeps only what it needs to stay connected, with Plaid's access pass encrypted. [Exactly what it keeps](https://vestige.help/trust/bank-sync).
  - **Barcode scanning** sends only the barcode number to Open Food Facts, **VIN lookup** sends only the VIN to NHTSA's free vehicle database, and **recipes from a link** send only the link to Vestige's recipe reader (or your own server, if you run one).

See [Data and privacy](docs/data-and-privacy.md) for the details.

## Try it

Open **[app.vestige.help](https://app.vestige.help)** in Safari, Chrome or Edge. It works on phones and computers, and you can add it to your Home Screen or Dock so it opens like an app and works offline. Tap **Look around with sample data** on the first screen to explore with the sample family before entering your own numbers.

## What's new

Lately: a one-question welcome screen, recipes saved from a link or from Safari, colors that match [vestige.help](https://vestige.help), and faster bank sync.

Vestige is in pre-release (0.x), and 1.0 is saved for when it's ready for everyone. Every release is in the [Changelog](CHANGELOG.md), and in the app under **your menu → What's new**.

## The guide

| Page | What's in it |
| --- | --- |
| [Getting started](docs/getting-started.md) | Opening Vestige, adding it to your Home Screen, and first-time setup |
| [Using Vestige](docs/using-vestige.md) | A short tour of the pages |
| [Data and privacy](docs/data-and-privacy.md) | Where your data lives, save files, backups, and what clearing your browser does |
| [Sync between devices](docs/sync.md) | Pairing your phone and computer, and running your own relay if you want to |
| [Host your own copy](docs/host-your-own.md) | Running Vestige and the relay on your own free Cloudflare account |
| [FAQ and fixes](docs/faq.md) | Common questions and what to do when something looks wrong |

For people working on the code: [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

## Cost and license

The app is free and stays free, with no ads and no tracking. Bank sync will be an optional paid add-on, because Plaid charges for each connection. Vestige is open source under the [AGPL-3.0](LICENSE).
