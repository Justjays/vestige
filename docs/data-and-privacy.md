# Data and privacy

Vestige has no accounts and no database of your data. This page explains where your data lives, how to keep it safe, and the few optional cases where anything leaves your device.

## Where your data lives

Everything you enter is saved **in your browser, on this device**. Vestige saves after every change, so there's no Save button to remember.

That has two consequences worth knowing:

- **Each browser keeps its own copy.** Vestige in Safari and Vestige in Chrome on the same computer are two separate copies. To have the same data on your phone and computer, use a save file, a backup or [sync](sync.md).
- **Clearing your browser's website data erases Vestige's copy** on that device. That's why save files and backups matter (see below).

> **iPhone tip:** iOS can clear website data in a regular Safari tab after a week without visits. Add Vestige to your Home Screen (see [Getting started](getting-started.md)) and always open it from there. The Home Screen app keeps its data.

## Your save file (recommended)

In **Chrome or Edge on a computer**, Vestige can keep a file on your computer up to date for you: pick it once, and every change is written to it a moment later.

- Set it up in **Settings → Save file**, or from **Choose a save file** on Home.
- Put the file somewhere that's backed up, like iCloud Drive, OneDrive, Google Drive or Dropbox.
- You can **password-protect** the save file. Vestige locks it before writing, and you'll need the password to open it. If you forget the password, the file can't be unlocked, by anyone.
- On a new computer or browser, choose **Open my save file** on the welcome screen to pick up where you left off.

Safari and phones don't allow apps to keep a file updated like this. On those, use backups.

## Backups

A backup is a dated snapshot file, such as `vestige-backup-2026-12-04.json`, that you keep somewhere safe.

- Make one in **Settings → Backup → Save backup file**. Backups include receipt photos.
- Bring one back with **Restore from backup…**.
- Vestige reminds you on Home when you haven't made a backup in a while.

## Automatic safety copies

Before anything big, like an update, a bank import or restoring a backup, Vestige quietly saves a copy of your data on this device and keeps the last six. If something goes wrong, roll back from **your menu → Safety copies**. Safety copies live on the same device, so they don't replace backups.

## Files from earlier versions

Vestige opens save files and backups made by every earlier version, so nothing you saved before gets left behind.

## What Vestige never does

- It never sees your bank username or password. Your bank is connected only if you turn on [bank sync](#what-bank-sync-does-only-if-you-turn-it-on).
- It has no analytics, no ads and no tracking.
- It never sends your data anywhere, except the optional sync and bank sync below. **Recipes from a link** send only that link to Vestige's recipe reader, which opens the page and sends back the recipe. It keeps no record of which recipes you save. **VIN lookup** in Garage sends only the VIN, when you tap Look it up, to NHTSA, the US government's free vehicle database. **Save from Safari** (an iPhone Shortcut) uses no server at all: the recipe is copied from the page you have open and pasted into Vestige.

## What sync sends (only if you turn it on)

[Sync](sync.md) lets your phone and computer share the same data. When it's on:

- Your data is **locked (encrypted) on your device** before it leaves, using a key made from your 16-character pairing phrase.
- The locked copy goes to **a relay that you set up** on your own Cloudflare account. The relay only holds the scrambled copy, one per set of paired devices, replaced each time you sync. It keeps no history.
- **The pairing phrase and the key never leave your devices.** The relay can't read your data, and neither can the person who runs it.
- Anyone with **both** your pairing phrase **and** your relay address could unlock your synced data, so keep the phrase to yourself.

## What bank sync does (only if you turn it on)

Bank sync is an optional add-on, in private testing for now. Without it, bank transactions come in only when you type them or import a file.

- You sign in to your bank on **Plaid's** page. Vestige never sees your username or password.
- New transactions and balances pass through Vestige's bank sync server to your device. The server **doesn't store them**.
- To stay connected, the server keeps Plaid's access pass (encrypted), your bank's name, your account names, the last 4 digits and type of each account, and a bookmark of where the last sync stopped.
- Disconnecting a bank deletes all of that and tells Plaid to end the connection.

More detail: [Bank sync and Plaid](https://vestige.help/trust/bank-sync).

## Hide amounts

**Your menu → Hide amounts** blurs dollar amounts on screen, which is handy in public or when sharing your screen. It changes nothing in your data.
