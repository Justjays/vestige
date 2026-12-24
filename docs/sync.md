# Sync between devices

Sync keeps Vestige the same on your phone and computer. Change something on one, and it shows up on the other within a few seconds of opening Vestige.

Sync is **optional**. Your data is locked on your device before it leaves, and passes through Vestige's relay, which can't read it. If you'd rather not use Vestige's relay, you can [run your own](#run-your-own-relay).

## How it works

1. On one device, Vestige creates a **pairing phrase** (16 characters, like `ABCD-EFGH-JKLM-NPQR`) and shows it as a code to scan.
2. Your data is **locked on the device** with a key made from that phrase, then sent to the relay.
3. Your other device, paired with the same phrase, downloads the locked copy and unlocks it.

The relay is a simple mailbox. It holds locked copies for each set of paired devices: the newest one, and older saves for 30 days. It can't read anything, and the phrase never leaves your devices.

## Set it up

1. On the device that has your data, go to **Settings → Sync between devices** and tap **Turn on sync**. A code appears.
2. On your other device, open Vestige. On iPhone, use the Home Screen app. Go to **Settings → Sync between devices** and tap **Scan the code**.
3. Point the camera at the code. No camera? Tap **Type the phrase instead**.

To add another device later, tap **Add another device** to see the code again.

That's it. Each device syncs when you open Vestige, after you make changes, and every so often while it's open. **Sync now** forces it.

## If both devices changed something

Both sets of changes are kept. Vestige compares each device with the last copy they shared, then combines them item by item: a purchase added on your phone and a bill edited on your computer both stay. If both changed the very same thing, the newer change wins, and **Settings → Sync between devices** offers this device's copy back.

## Seeing your phrase again

**Settings → Sync between devices → Add another device.** Don't share the code or phrase, or post a picture of it: anyone who has it could unlock your synced data.

## Getting an older copy back

**Settings → Sync between devices → Get an older copy back** shows an earlier save. The relay keeps the last 10 saves, then one an hour for 2 days and one a day for 30 days, all still locked. Pick a time, check that it's the right copy, then tap **Use this copy**. What's on the device now is kept, so you can undo it. If you run your own relay, update it first.

## Lost a phone, or want a fresh start?

On a device you still have, tap **Make a new code**. This erases the copy on your relay and starts over with a new key. The lost phone stops getting updates. Pair your other devices again with the new code.

## Turning sync off

Tap **Turn off on this device**. Syncing stops there, and your data stays on the device.

## Run your own relay

This takes about 10 minutes, once. You need:
- A free Cloudflare account: <https://dash.cloudflare.com/sign-up>
- Node.js on your computer. Check by typing `node -v` in Terminal (Mac) or PowerShell (Windows). If it isn't found, install the LTS version from <https://nodejs.org>.
- The `relay` folder from this repository: on GitHub, click **Code → Download ZIP** and unzip it.

Then:

1. Open Terminal (or PowerShell) and go to the `relay` folder. Type `cd `, drag the folder into the window, and press Return.
2. Sign in to Cloudflare. A browser window opens; click **Allow**.
   ```
   npx wrangler login
   ```
3. Put the relay online:
   ```
   npx wrangler deploy
   ```
   When it finishes, it prints your relay address, something like `https://vestige-relay.YOUR-NAME.workers.dev`.
4. Open that address in a browser. You should see `{"ok":true,"app":"vestige-relay"}`.

The relay runs on Cloudflare's free plan. A couple of people syncing a few devices use a tiny fraction of the free allowance.

Then, on your first device, open **Use my own relay** under Sync between devices, paste the address, and turn on sync. The code you scan carries the address, so your other devices don't need it typed.

## Good to know about your own relay

- **Built-in limits:** it only accepts locked Vestige copies (anything else is refused), at most 20 MB each, and holds at most 50 mailboxes in total. One mailbox covers all devices paired with one phrase. So even if a stranger found your relay address, they couldn't read anything or fill your account with junk. To allow more, change `MAX_BOXES` in `relay/wrangler.toml` and run `npx wrangler deploy` again.
- **Your own domain:** if your domain is on Cloudflare, you can give the relay an address like `https://sync.yourdomain.com`. In the Cloudflare dashboard, go to **Workers & Pages → vestige-relay → Settings → Domains & Routes → Add → Custom domain**. Then use that address on every device.
- **Updating the relay:** run `npx wrangler deploy` again from the `relay` folder.
- **Removing it:** in the Cloudflare dashboard, go to **Workers & Pages → vestige-relay → Settings → Delete**.

## Sharing groceries with your household (Life Labs)

**Life → Meals → Share with your household** shares just the grocery list, recipes and dinner plan with the people you live with. It uses the same relay but its own household phrase, so it never touches your device sync. Money, food logs, weight and habits stay private on each phone.

Changes merge item by item: if two people add or check off groceries at the same time, both changes are kept, and an item someone deleted stays deleted.

Having trouble? See [FAQ and fixes](faq.md#sync).
