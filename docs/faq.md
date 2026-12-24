# FAQ and fixes

## General

**Is Vestige really free?**
Yes. Every section is free, with no ads and no tracking. Bank sync will be an optional paid add-on, because Plaid charges for each connection. You never need it.

**Do I need an account?**
No. There's nothing to sign up for.

**Does Vestige connect to my bank?**
Only if you want it to. You can enter transactions yourself, or download a CSV file from your bank's website and import it in **Settings → Import and export**. Vestige skips anything you already have. Bank sync, through Plaid, is an optional add-on in private testing. See [Data and privacy](data-and-privacy.md).

**Does Marking a bill paid change my balance?**
Not by default. It only checks the bill off. Your balances change when you update them from your bank. To have balances move with new transactions instead, see **Settings → Money → How balances change**.

**I'm paid by the hour / on salary. Can I switch?**
Yes: **Settings → How you're paid**. Switching only shows or hides things. Hours, pay rates and logged paychecks are kept.

**Where did the Calendar go?**
It's in **Plans** now, with paydays, bills, to-dos and important dates together.

## My data is missing

Work through these in order:

1. **Are you in the same browser and at the same web address as before?** Each browser, and each web address, keeps its own data. On iPhone, make sure you opened the **Home Screen app**, not a Safari tab (or the other way around).
2. **Using a save file?** On the welcome screen, choose **Open my save file** and pick it.
3. **Have a backup?** **Settings → Backup → Restore from backup…**
4. **Something just went wrong after an import or update?** **Your menu → Safety copies** can roll back to a copy from before.
5. **Using sync?** Pair this device again with your phrase (see [Sync](sync.md)), and your data comes back from your other device.

If none of these apply and the browser's website data was cleared, the data on that device is gone. That's why a save file or regular backups matter.

## iPhone and Safari

**Safari keeps clearing my data.**
iOS can clear website data in a regular Safari tab after a week without visits. Add Vestige to your Home Screen (Share → Add to Home Screen) and always open it from there. Then restore your latest backup into the Home Screen app once.

**Why can't I choose a save file on my iPhone or in Safari?**
Only Chrome and Edge on a computer let a web app keep a file up to date. On iPhone and in Safari, save a backup now and then to iCloud Drive or Files, or use sync.

## Sync

**"Check your internet connection."**
Your device couldn't reach the relay. Check you're online. If you run your own relay, check its address is exactly right (open it in a browser: it should say `{"ok":true,"app":"vestige-relay"}`).

**"That phrase doesn't match this mailbox."**
Scan the code again, or check the phrase is typed exactly (letters and numbers, dashes optional). If you run your own relay, both devices need the same address. If you made a new phrase on one device, the old phrase no longer works anywhere.

**"Your relay is full."**
A relay holds a set number of mailboxes, one per set of paired devices. Vestige's own relay can fill up too; if it does, try again later or run your own. **Make a new code** erases the old mailbox before starting a new one, so this usually only happens if several groups of devices share one relay. If it's your relay, raise `MAX_BOXES` in `relay/wrangler.toml` and deploy the relay again.

**Something I entered disappeared after syncing.**
If both devices changed things before syncing, both sets of changes are kept. Only when both changed the very same thing does the newer change win. Vestige then shows **Changed on both devices** in **Settings → Sync between devices**. Tap **Bring back this device's copy**.

**Can I use someone else's relay?**
You can, if you trust them to keep it running. They can't read your data without your phrase. That goes for Vestige's own relay too, which is what sync uses unless you put in another address.

## Moving to a new phone or computer

- **Save file:** on Vestige's welcome screen, choose **Open my save file**.
- **Backup:** **Settings → Backup → Restore from backup…**
- **Sync:** pair the new device with your phrase (see [Sync](sync.md)).

Vestige opens files saved by any earlier version.

## Updates

**How do I get updates?**
When a new version is out, Vestige shows **Update ready** as you open it. Tap **Update now** to switch. If you're already using it, the button shows at the top instead. Your data stays as it is.

**Where can I see what changed?**
**Your menu → What's new**, then **See all patch notes**. Or read the [Changelog](../CHANGELOG.md).
