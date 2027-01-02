# Changelog

What changed in each Vestige release, from the first build to now. The app shows a shorter version, with each day's changes in one entry, under **your menu → What's new → See all patch notes**.

Vestige is in pre-release. Versions are 0.x, and 1.0 is saved for when the app is ready for everyone. Money and Life share one version number.

## 0.9.71 — testing now · Graphite and Black, and rings for Household and Garage
- Look: Glass comes in three colors, Original, Graphite (dark gray, silver rings) and Black (true black), under Settings, Look. Yellow, coral and green keep their meaning in each.
- Household, Maintenance: a ring with one piece per task, colored by overdue, this week, this month or later, replaces the three number boxes. Tasks are split into Coming up and Later, and each row's ring fills as the task gets closer to due.
- Garage: a gauge for each of the next six services shows how used up it is, by miles or by time, whichever is further along. What it cost is a new chart of the last 12 months. Service and Dates rows have rings.
- Both, on computers and tablets: tap a row to edit it. Phones keep one line per row.

## 0.9.70 — Dec 31, 2026 · Rings on your lists, and no box in a box
- Needs you, Net worth, Habits, Your goals and My foods: each row has a small ring with its icon. It shows how close a bill is, which payment of a plan is next, how far past its limit a category is, an item's share of what you own or owe, days done this week, or progress on a goal. Coming up has them on computers.
- Lists inside a card no longer have a box of their own. Their rows line up with the card's title, with a thin line between them.
- Needs you, on phones and tablets: Show less sits at the end of the open list, amounts are on the right, and the tip about limits shows when a row is open.
- Removed code nothing used anymore, including older versions of the Home, Bills and Brief cards.

## 0.9.69 — Dec 30, 2026 · Your balance first on phones, and small visual fixes
- Home, on phones: Quick add sits right under the balance card, above the tiles.
- Bills and Budget, on phones and tablets: the month strip opens centered on the month you're on. It was sent back to its start after being centered.
- Net worth and Threads: chart labels are a readable size on phones and tablets.
- Bills, on computers: Subscriptions, Payment plans, Money coming back and Buy now, pay later no longer draw a box inside their box.
- Phones and tablets: account and car names in the icon row match the other labels when they fit, and aren't cut off.
- Buttons in Meds, Garage's history and Play's Projects no longer touch, and sleep dates stay on one line.
- Recipes: one Add recipe button, which opens the choice to paste a link or type it in. The menu has a solid background.
- Eat: the week's calorie numbers sit under each day, clear of the target line.
- Transactions: with one account picked, the in and out totals under the list count money moved between accounts. The ••• menu no longer runs a name and its tag together.
- Tablets: a last row that isn't full is spread across the page, as on computers.
- Phones: add buttons above a list are their normal size, and Household's third box fills its row.
- Bills and Reports: every section heading has the same weight.

## 0.9.68 — Dec 29, 2026 · A new icon to match Glass
- Look: one new icon, a V in frosted glass, replaces the app's logo everywhere it shows and the Home Screen, browser tab and notification icons. iPhones and iPads keep the old Home Screen icon until Vestige is added again.

## 0.9.67 — Dec 28, 2026 · A new look: Glass
- Look: Glass is the default on computers and phones. See-through panels over soft color, the Figtree font, thin rings and no orange glow. It only restyles, so pages, tabs and buttons are the same. Settings, Look switches to Classic per device (`vestige-look`), which brings back its font, color and tab choices.
- Computers: the icon tabs and the page's buttons share one bar that stays at the top. In narrow windows the main button shrinks to its icon.
- Home: the ring shows what's free to spend, with about how much that is a day until payday.
- Transactions: Add transaction opens the quick add form when it's folded. Before, it did nothing.
- Play, on computers: Tonight suggests one game with a Start button. The ring shows goal progress, then counts down the time. Stop saves the session, and one left running for over 6 hours opens so the minutes can be fixed. A month chart shows every day by game, with its sessions a click away. Games opens with a ring of time by game, this month or all time. Goals and Projects are rows that open in place. Phones keep their page.
- Home, on computers: the top card's box labels stay on one line in narrow windows.
- Home: the checking ring is on tablets and phones too, in place of the old card. On tablets Quick add sits under it, as on computers. On phones the ring is on top with the boxes and tiles below.

## 0.9.66 — Dec 26, 2026 · Rings for where your money went and what's in checking
- Reports: Money flow is a ring at the top of the page, in place of the spent ring. The thick ring shows the groups and what was kept, the thin one the categories inside them. Each group opens to its categories, with last month and usual, and each category to its purchases. The By category list is gone, since Budget shows the same details. Flow brings back the diagram and the old page.
- Home, on computers: the checking card is built like Budget and Bills. A ring splits the balance into bills before payday and what's free, boxes give the amounts and the next payday, and tiles hold savings, pending charges, the next bill, cards and this month's spending. It says how much you're short when the bills are more than the balance. Phones keep their card.

## 0.9.65 — Dec 25, 2026 · Sync that keeps changes from both devices, and a better Home on computers
- Sync: changes from both devices are combined item by item, even ones made offline. Before, the newer copy replaced the older one. If both changed the very same thing, the newer change is kept and the other can be brought back.
- Sync: pair by scanning a code. Vestige's relay is used by default, so there's no address to type. Your own relay is still an option.
- Home, on computers: Needs you and Coming up are matching lists, split at payday, with what's free to spend on top. Mark paid, Review and Start are on the row. Quiet weeks fill in from the to-do list.
- No gaps on computers: parts side by side end level on every page, whatever is in them, and stay level when a row opens. One shared layout pass (`lvPage`) does it, and `tools/qa/gap_check.py` fails if any page has a gap.
- Buy now, pay later: on phones, opening or closing an app keeps the page where it is.
- Pay schedule: the payday and take-home boxes no longer overlap on iPhones. Other forms with a date box got the same fix.
- Bills: on phones, the page no longer shifts when it updates.

## 0.9.64 — Dec 23, 2026 · New pages behind the icons, a bigger People page and clearer charts
- About: rewritten to match the website, in short cards that are easier to read on phones.
- Garage: VIN lookup fills in the year, make, model, engine, trim and body from NHTSA's free database, with typo checks and the same review screen. Only the VIN is sent. Horsepower and fuel type are left out because the database gets some trims wrong.
- Garage: Paste car info replaces Paste specs. It sorts a whole answer or manual page into vehicle details, specs, service reminders and notes, with a screen to check and fix it before saving. Source links in the text are left out.
- Garage: specs without a set spot are kept under their own names, notes show on the page, and Delete pasted info clears a paste in one go, with Undo.
- The icons on Home, Net worth, Journal and Career open pages of their own. The first icon is the whole page as it was.
- Home: Brain dump holds a thought until you send it to your to-dos, calendar, groceries or someone's gift ideas. Threads shows which parts of your life move together, worked out on your device from the days you log.
- Net worth: Milestones shows the round numbers passed, the next one and about when. Future estimates 1, 5 and 10 years, with sliders. Own and Owe are a card each.
- Journal: Let it go burns what you write and never saves it. Good things is a jar you can shake to pull a good moment back out.
- Career: Wins turns into a list for a review, Pay history charts every raise and job, and Job hunt tracks jobs from eyeing to offer. Interviews show in Key dates and on the Plans calendar.
- People is one page with four new parts. Circle shows how long it's been since you talked with each person. Year lays out 12 months of birthdays and dates with what they cost in gifts. Gifts keeps ideas, budgets and what's bought, holidays included. Visits keeps what to bring, cook, buy and get ready, can use saved recipes, and shows on the Plans calendar. A visit can last several days and repeat, such as every other weekend, with a fresh list each time and a way to skip one.
- Budget: Your month's plan uses rows with bars. An opened category shows where the money went and month-by-month columns.
- Goals: opened debts show how much of each payment comes off the balance, and what you'll still owe each year.
- Bills has a new look: a row with a bar for each bill, and paid ones fold away. The data doesn't change.
- Buy now, pay later, on computers: left to pay, next payment and available on top, then one row per app that opens in place, with a bar for each payment.
- Reports uses rows and bars on every tab, with less text. Usual amounts skip months with nothing logged.
- Transactions follows the account you pick at the top.
- Home starts with In checking, then Quick add on computers. The quick transaction buttons under it were removed.
- Every page has icons at the top that take you down to that part. They stay on screen as you scroll, and the page fades out under them.
- On computers, short parts sit side by side and end level.
- On phones there is one row of icons, all the same size, that swipes between Home, Money, House, You and Growth. The plus button opens a labeled menu, and More left the bottom bar.
- Eat, on phones: the four food tiles sit two by two.
- On phones and tablets, forms open without the keyboard. It waits until you tap a box.
- Recipes has one add button next to search, for pasting a link or typing one in.
- Settings is one page of rows that show what each thing is set to and open in place. Rules are under Import, safety copies are inside Backup, and Start over is now Erase all data. On phones, the round button opens Settings.
- Phones: every list is one line per row, like Bills: the name, the date or amount that matters, and the tick. Tap a row for the details and other buttons. Medicines keep their dose buttons on the line. Eat, Letters and the sleep log use the full width.
- Fixed on phones: the transaction menu has its Hide button back, and no longer says a purchase is due.
- Paychecks: the deduction percentage follows what you really take home. Typing your usual take-home in Pay rates or your pay schedule sets it, a percentage you type is used right away, estimates you didn't change no longer count as real paychecks, and a bank deposit keeps the hours of the paycheck it replaces.
- Updates: a new version no longer loads by itself. Vestige asks when you open it, and switches when you tap Update now.
- Sync: fixed pairing sometimes sending a device's older data over newer data. The relay now keeps your last 10 saves, then one an hour for 2 days and one a day for 30 days, and the sync page can bring one back (needs the updated relay).
- Sync: Bring back this device's copy, Make a new phrase and Turn off on this device are on the sync page again instead of under Tips.

## 0.9.63 — Dec 22, 2026 · Goal rings, a new font and a cleaner look
- Savings goals and sinking funds are cards with two rings: everything saved, and this month's share. Tapping one opens your pace, what you've added over six months, and the buttons.
- Add a goal is an empty ring after your goals, with three plain-word choices and the ready-made goals. Skip this month is a small link. Delete is inside Edit.
- What would it take? was removed from Goals.
- Home: Where it's going has a chart of this month's spending against last month's, with the difference by the same day. Recent shows six rows at most, up to three of them pending, and both cards fill the same height.
- Sleep is logged in two steps: Good night when you go to bed, I'm awake when you're up. Naps can be added to the same day, and past nights or just the hours still work.
- Eat: the date and Quick add share one card, and on other days the box names the day you're adding to. Back to today sits next to the date.
- Health, Today: food, Today's list, medications and Patterns fill two columns that end at the same height, in place of a food card stretched to match the other side.
- New font, Inter, with Figtree and Nunito as choices.
- One sidebar on computers, with a color for each group. The other sidebar styles are gone.
- Font, color, tab style and text size share one Look card in Settings, App & display.
- One line at the top of the page says when an update is ready, and once more after it loads. It replaces two pop-ups and the banner on Home.
- Patch notes are sorted by day, with a tab for each part of the app.
- What's new, About and Security sit at the bottom of every Settings tab, next to your version number, in place of the About card.
- Preview sample data moved to Settings, Save & backup.
- The small footer on other pages now says "Your data lives on this device".
- Rewind: arrows step back a month or a year at a time, to the first month with anything logged. They replace This month, Last month and This year.
- The Update ready line comes back if tapping it loads the old version while an update is still rolling out.
- Sync: an empty device can no longer replace the data on your other devices. It gets the synced data back instead. Before, a paired device that lost its data could blank the others and keep showing the welcome screen.
- Sync: devices that still had the relay's old address switch to the new one by themselves. Turning on sync on an empty device asks first.
- On phones, a double tap no longer zooms the page.
- On phones, pages with two rows of tabs slide the logo and section tabs away as you scroll. The page's own tabs stay at the top.
- On phones, More is a full page instead of a pop-up.
- If you picked Recipes, Vestige opens straight to them until money is set up. Home is one tap away.
- Pasting a link to a list of recipes says so, instead of saying the recipe can't be read.
- The welcome screen has a Look around with sample data button.
- Security: habit names, to-dos, photos in backups and shared household items are cleaned or escaped before they're shown. A tampered file could have put its own markup on a page, though the security policy already blocked it from running script.
- The welcome screen can be closed, and never comes back in a new window once you tap anything on it. Everything opens the regular Home. Tapping a tab leaves money setup.
- The welcome screen shows the update line when an update is ready.
- Recipe links always use Vestige's recipe reader, unless you pick your own server under How links work, Advanced. A wrong sync address no longer breaks them.
- Paychecks: a bank deposit replaces a paycheck you logged by hand only when it's about the same size (60% to 160%). A side job's payroll stays separate. Every swap shows a message with Undo.
- Quick add for food reads weights, slices and cups, small/medium/large, calories you type, and several foods joined by "and". It asks instead of guessing when it can't tell.
- What if: pressing See the ripple without a date shows a message instead of doing nothing. The counts at the top match the checklists.
- Font, color, tab style and text size can be changed while sample data is showing.
- A bill paused from next month shows "Pauses Jan" and a Don't pause button. Names can't be only spaces. Leftover mentions of Progress and Plan now use the current section names.

## 0.9.62 — Dec 21, 2026 · Fewer save reminders
- The Unsaved changes bar no longer shows up every time you open Vestige. Your changes are still kept on your device as you make them.
- Vestige reminds you to save a backup about once a week instead, and saving to a file counts as a backup.
- Patch notes are easier to read: each day's changes are together in one entry.

## 0.9.61 — Dec 21, 2026 · Pending charges counted once
- Home no longer takes pending charges out of a balance that already had them taken out. With bank sync, the big number is what you really have.

## 0.9.60 — Dec 21, 2026 · Find missing transactions
- Find missing transactions, next to Sync now, asks your bank for the last 30 days again and tells you what it sent. Ones you already have are skipped.

## 0.9.59 — Dec 21, 2026 · Bank sync key fix
- Your bank sync key stays out of backup files even if another of your devices is still on an older version.

## 0.9.58 — Dec 21, 2026 · Faster bank sync
- Sync now has your bank checked right then, instead of only picking up what was already waiting. Up to once every 15 minutes.
- Vestige also syncs on its own every 30 minutes while it's open, instead of every 4 hours.
- Unlocking only asks for your key. No more server address.
- Unlock one device and the others you sync with unlock too.
- After you sign in to your bank, Vestige notices when you come back.

## 0.9.57 — Dec 21, 2026 · One look for every top bar
- Every page with a bar across the top now uses the same look: an icon over a word, with an ember outline on where you are.
- Settings, Vault, the accounts on Transactions, and the section bar on phones all got it.
- Each tab has an icon that fits its page: a wrench for Maintenance, a moon for Tonight, a car for each car.
- On a phone, Settings shows all eight sections at once instead of a row you had to scroll.
- In the Vault, Lock now sits in the bar with your items and emergency sheet.

## 0.9.56 — Dec 21, 2026 · Colors to match the website
- Vestige now wears the same colors as vestige.help: midnight navy, bright ember, teal and dusk.
- Main buttons are ember. Other buttons are navy with a thin outline and easier to read.
- Late and past due are a pinker red, so they never look like a button.
- The other colors in Settings, App & display still work and sit on the same navy.

## 0.9.55 — Dec 21, 2026 · Save recipes from Safari
- Some sites, like Allrecipes, block recipe links. Now your iPhone can read the recipe from the page you have open in Safari.
- Set up the Save to Vestige shortcut once, under From a link. Then tap Share, Save to Vestige, and paste.
- It saves just like a link does: category, servings, time, ingredients, steps, the link back, and calories when the site lists them.
- Nothing goes through a server. The recipe goes from Safari to Vestige on your phone.

## 0.9.54 — Dec 21, 2026 · A simpler start
- Vestige opens with one question: what do you want help with first? Pick Recipes, Money, Home and car, or Everything, and you go straight there.
- Every section stays in the menu. Money questions wait until you open Money.
- Money setup starts with one number, and any step can be skipped.
- Used Vestige before? I already use Vestige opens your save file or pairs with your other device.
- Until your money is set up, Home shows ways to start instead of an empty balance.
- On a computer, the whole sidebar now fits on your screen. Every page is always in the same spot, with nothing to scroll or open.
- Short notes like 1 late or 4 new show which page needs you.
- The Home group is now called House, so it isn't mixed up with your Home page.
- Liked it the old way? Pick another look in Settings, App & display, Sidebar.
- With no recipes yet, the paste box is right on the Recipes page.
- Previewing sample data now sets recipes, cars and other non-money entries aside safely too.

## 0.9.53 — Dec 21, 2026 · Recipe links just work
- Saving a recipe from a link needs no setup. Paste the link and it's saved.
- Recipe links have nothing to do with syncing your devices, and the app no longer says they do. See How links work under the paste box.
- If you're offline, Vestige says so and lets you paste the recipe's text instead.
- Run your own server? Pick it under How links work, Advanced.
- Sync's inner labels now carry the Vestige name. Devices that are already paired move over by themselves the next time they open.
- Pairing a new device? Open Vestige on your other device first so it can update.
- Recipes, journal, habits, garage and other non-money entries now count as data worth protecting: you get the reminder to save a copy, and a warning before pairing replaces what's on this device.

## 0.9.52 — Dec 21, 2026 · Home opens properly again
- Home no longer shows "This page couldn't load" when you first open Vestige. Your data was never affected.

## 0.9.51 — Dec 21, 2026 · A new home at app.vestige.help
- Vestige now lives at app.vestige.help. The old address still works for now.
- Each address keeps its own data. To move, save a backup at the old address and open it at the new one.
- Links to the project's page on GitHub use its current name.

## 0.9.50 — Dec 21, 2026 · Pending bank charges and At a glance
- The right side of the top card on Home is now At a glance: savings, pending charges, your next bill, what your cards owe and what you've spent this month, one line each.
- Home shows your checking balance after pending charges, in a soft color, right under the balance.
- Pending charges from your bank now show in Recent and on Transactions with a dashed orange outline, a clock and a Pending tag. The sample data has a few so you can see them.
- They aren't counted in your budget or totals. When the charge posts, it comes in to review as usual and the pending one goes away.

## 0.9.49 — Dec 21, 2026 · A new About page
- Rewrote the maker's story and updated the notes on your data.

## 0.9.48 — Dec 20, 2026 · Transactions like Bills
- Transactions is laid out like Bills, in one list with the newest first.
- Rows match Bills, with Edit, Hide and Delete on each one.

## 0.9.47 — Dec 20, 2026 · Folding sidebar sections
- Tap a sidebar heading to fold that section away. Your choice is remembered on this device.

## 0.9.46 — Dec 20, 2026 · Sidebar fix
- The sidebar is back how it was: the pinned version could cover the page.

## 0.9.45 — Dec 20, 2026 · Transactions page
- Transactions has its own tab under Money, in the same style as Bills.
- Search looks through every month.
- A ring with Spent, Limit and Left at the top, then one list with dates.
- Accounts, balances and quick add moved into one panel on that page.

## 0.9.44 — Dec 20, 2026 · Automatic bank sync
- Bank sync runs when you open Vestige (up to every 4 hours) and updates linked account balances.

## 0.9.43 — Dec 20, 2026 · Sync fix
- Goals no longer fails without a current pay period, which made sync refuse a copy as damaged.

## 0.9.42 — Dec 20, 2026 · Bank sync
- Optional paid bank sync (early): connect a bank through Plaid; new transactions wait in To review.

## 0.9.41 — Dec 20, 2026 · Choose what Vestige shows
- Settings, Sections: hide any part of Vestige you don't use.

## 0.9.40 — Dec 20, 2026 · Phone tabs and sample Net worth
- Phone bottom bar matches the new groups: Home, Money, You and More; More lists Plans, Rewind, Home and Growth pages.
- Sample data: Net worth no longer counts the sample loans and card twice.

## 0.9.39 — Dec 20, 2026 · One new font
- Nunito everywhere (built in); the font picker is removed
- About: new By the numbers section (lines of code, saved edits, releases)

## 0.9.38 — Dec 19, 2026 · Sidebar regrouped
- Sidebar regrouped into Money, Home, You and Growth; Progress renamed Goals.

## 0.9.37 — Dec 19, 2026 · Bills, slim rows
- Bills list redesigned as slim rows matching Budget

## 0.9.36 — Dec 19, 2026 · Budget categories, slim rows
- Budget categories redesigned as slim rows, problems sorted first

## 0.9.35 — Dec 19, 2026 · No more page title headers
- Remove the icon-and-title page headers on every page

## 0.9.34 — Dec 19, 2026 · Bills, simpler
- Bills drops its List/Calendar switch; header links to the Plans calendar

## 0.9.33 — Dec 19, 2026 · Bills, Budget-style
- Bills gets a Budget-style hero; month strip centers on the chosen month

## 0.9.32 — Dec 19, 2026 · Money flow: months, compare and colors
- Money flow: month arrows, compare two months, color schemes; Where it went treemap removed

## 0.9.31 — Dec 19, 2026 · Net worth, tidier
- Net worth layout: chart full width, Own and Owe side by side, compact rows

## 0.9.30 — Dec 19, 2026 · What if, as one checklist
- What if results become one grouped checklist

## 0.9.29 — Dec 19, 2026 · Tighter What if results
- What if results flow into columns without gaps

## 0.9.28 — Dec 19, 2026 · Journal, just the journal
- Journal redesigned as journal-only (prompt, streak, week, month, patterns, history); Today's list moves to Health > Today

## 0.9.27 — Dec 19, 2026 · A new sample family
- New sample family persona (from the sample-data work), combined with everything through 0.9.26

## 0.9.26 — Dec 19, 2026 · Pages in a better order
- Budget drops repeated paycheck list; Bills folds the balancer; Habits, Eat and Garage reordered

## 0.9.25 — Dec 19, 2026 · Old Labs tools retired
- Wish list, Holiday fund and Insurance list data move into Dreams, People/Plans and Vault; Car costs already lives in Garage

## 0.9.24 — Dec 19, 2026 · Journal, Rewind and a tidier Reports
- Life Today becomes Journal; journal sleep shares Health's log; Month in Review moves to Rewind; Reports split into tabs with repeats removed

## 0.9.23 — Dec 19, 2026 · Recipes in Health, one set of lists
- Recipes moves into Health as a tab; Household Lists include Groceries (shared with Eat)

## 0.9.22 — Dec 19, 2026 · One to-do list
- To-dos get one home: Plans > To-dos; Habits page drops its to-do card

## 0.9.21 — Dec 19, 2026 · Ripple joins Plans
- Ripple moved into Plans as the What if tab

## 0.9.20 — Dec 19, 2026 · Cleaner scrolling
- Hide scrollbars in the sidebar and tab rows

## 0.9.19 — Dec 19, 2026 · Rewind
- Story of your month or year from your own logs, On this day look-backs, and sealed letters to future you that open on a date, a goal or a credential

## 0.9.18 — Dec 19, 2026 · Ripple
- Enter a plan and see everything it touches across Money, Garage, Health, People, Household, Career, Vault and Plans; save it as a checklist or a trip

## 0.9.17 — Dec 19, 2026 · Roomier on phones
- Task rows wrap on phones (title and details above, status and buttons below), across Household, Garage, Career and the other lists
- Garage history stacks each entry on phones, so Receipt and Edit stay on screen
- Tab and toggle buttons center their labels (patch notes tabs, Text size, flow detail)
- Removed the Price in hours of work Labs feature

## 0.9.16 — Dec 19, 2026 · Health, redesigned
- Health redesigned: Today rings and checklists, patterns, 30-day trends, sleep times and goal, medication dose schedule and supply

## 0.9.15 — Dec 19, 2026 · Plans
- Unified calendar across every section, trip planner tied to savings goals, dream list; Brief and ask bar; sample data

## 0.9.14 — Dec 19, 2026 · Vault
- Passcode-encrypted items, notes and photos; expiry reminders; emergency sheet; sample Vault

## 0.9.13 — Dec 19, 2026 · People
- Contacts with birthdays, dates, keep-in-touch goals, gift ideas and contact history; Brief and ask bar; sample data

## 0.9.12 — Dec 19, 2026 · Learn
- Courses (linkable to Career), reading list, flashcards with spaced review, study log, Brief and ask bar, sample data
- Labs removed from the Life section

## 0.9.11 — Dec 19, 2026 · Health
- Health hub: Food and Habits fold in as tabs; new Overview, Body (with sleep log) and Medications; Brief and ask bar integration; sample data

## 0.9.10 — Dec 19, 2026 · Play
- Tonight picker, games shelf, goals (count or checklist), projects shelf, sessions, Brief integration, sample data

## 0.9.9 — Dec 19, 2026 · Sample data
- Sample data now fills Household, Garage (with a sample receipt) and Career

## 0.9.8 — Dec 19, 2026 · Career
- Credentials (held, studying, want to earn) with expiry and renewal hours, starter lists, key dates, Brief integration

## 0.9.7 — Dec 19, 2026 · Garage
- Vehicles, service reminders (miles or date), receipt photos, gas log and mpg, specs sheet with lookup links and paste-in, key dates, Brief integration

## 0.9.6 — Dec 19, 2026 · Household, and a calmer Home
- Brief moved to its own page; Home slimmed (Needs you top 3, next payday only)
- Household: maintenance tasks, inventory and warranties, lists, projects with budget logging
- Brief knows about Household

## 0.9.5 — Dec 19, 2026 · Brief: your assistant on Home
- Morning card, ask-anything bar (answers from on-device data), weekly review, cross-section nudges

## 0.9.4 — Dec 19, 2026 · A sidebar with a choice of looks
- Four desktop sidebar styles: Floating (default), Classic, Accent bar, Rail

## 0.9.3 — Dec 19, 2026 · Reports that tell you more
- Month in Review, period trends with compare, spending treemap, 30/60/90-day forecast on Reports, age of money
- Tags and per-transaction edit history
- Roll over every category; goal templates
- Import presets for Monarch/YNAB/Mint with category, tag and note columns; remembered mappings
- Recurring finder: quarterly, twice-yearly, yearly, hand-entered charges

## Vestige 0.9.2 — Dec 19, 2026
*A money flow you can follow* · Money

### New
- **Money flow was redone.** It now runs from where your money came in, through Essentials, Lifestyle and Saving & debt, down to each category, with glowing bands that fade from one color to the next.
- **Hover or tap anything to follow it.** The rest fades, and a line below says how much it is and what share of your money in it was.
- **Groups, Both or Categories.** A switch above the chart picks how much detail to show. Phones start on Groups and wide screens start on Both.
- **A summary on top:** money in, spent, kept and the share you saved.

### Changed
- Up to 5 income sources and 9 categories show by name, and the smaller ones fold into a "More …" entry inside their own group so every group still adds up.

## Vestige 0.9.1 — Dec 19, 2026
*A new name and look* · Money + Life

### New
- **Vestige.** The app has a new name. A vestige is a trace that remains, which is what this app keeps for you: a clear record of your money and your days, stored on your own device.
- **A new logo.** A V whose left arm fades away like a trace left on a page. It's on the app icon, the header and the loading screen, in ember for Money and orange for Life.
- **A new color scheme.** An ink-dark base, vellum text and an ember accent. Settings → App & display also has Verdigris, Dusk, Rose and Vellum, and every pair of text and background was checked for contrast.

### Changed
- **One version history.** Money and Life now share one version number. The patch notes start over at 0.0.1 and run as pre-releases up to 0.9.1, with 1.0 saved for when the app is ready for everyone. They are also much shorter: 21 releases instead of 62.
- **Patch notes have an All / Money / Life switch,** and each release says which side it touched.

### Behind the scenes
- Everything you've saved carries over the first time Vestige opens: your data, history, sync pairing and settings. Your accent color starts fresh with the new look.
- Save files and backups from earlier builds open as before.

## Vestige 0.9.0 — Dec 12, 2026
*Goals, recipe costs and balance updates* · Money + Life

### Life · New
- **Life goals** on Habits: a target weight, or any goal like running a 5K. A target weight shows pounds to go, your pace over the last 4 weeks and a likely date, and milestones every 5 or 10 lb check themselves off from your weigh-ins. Other goals get milestones you check off yourself.
- **Habits tied to a goal,** with how often you kept them over the last 2 weeks. Once you have a goal, it also shows on Today.
- **Life Labs** is back with one idea to try: **Recipe costs**. Enter what ingredients cost and recipes and the grocery list show the real cost per serving. It starts switched off.

### Money · New in Labs
- **Mark paid can update a balance.** Turn it on in Settings → Accounts & pay → How balances change. Marking a bill paid asks which balance it came out of and shows the before and after; marking it unpaid puts the money back. It starts switched off.

### Fixed
- Opening a damaged or tampered backup in Restore is safer, and a broken payday no longer freezes the app.

## Vestige 0.8.1 — Dec 10, 2026
*Typed food and a home for recipes* · Life

### New
- **Restaurant food, typed the way you say it.** Chick-fil-A, Bojangles, McDonald's, Burger King and Taco Bell menus are built in and work offline. Type “I had an egg white grill from chick fila” in Quick add and it shows the match before you press Enter. Nothing you type is sent anywhere.
- **Recipes** has its own page, sorted into categories, with search by name or ingredient and filters for favorites, quick meals, high protein and not made lately. Cook mode shows one large step at a time with the ingredients to check off, and ½×, 2× and 3× scale the amounts.
- **How was today?** Tap a mood, add a few tags or a note, and look back at your year in color. Hours slept go on your check-in, and you can add or edit past days.
- **Routines:** ordered checklists for morning, evening or any time, made on Habits and ticked off on Today.

### Changed
- A shorter Today: calories, your check-in, your list and dinner tonight. Week in review moved to Habits.
- Accent color choices under Settings → App & display, and an optional evening check-in reminder under Settings → Life.

### Fixed
- On phones, a habit's menu button stays beside its name.

## Vestige 0.8.0 — Dec 8, 2026
*Trimmed for the public release* · Money + Life

### Money · Changed
- **Labs is closed.** The Tax estimator, Was I paid right?, Paystub details, Pick up a shift? and the Lean-paycheck plan are gone, because yearly tax tables and paycheck modelling aren't kept up. Anything you entered stays in your save file.
- **Staying in the app:** What would it take? (Progress), Money coming back and the Due date balancer (Bills), and Year-to-date pay (Reports).
- **What's new covers both sides.** After an update, a banner on Home and on Life's Today shows what changed, built from these patch notes. Update ready names the versions on the way, and an Updated notice shows on whatever page the app opens to.
- **On a computer,** Home opens with the logo, large, with the name and today's date beside your buttons. **On your phone,** the + button logs food on Life pages and adds a transaction everywhere else.

### Life · Changed
- **Life Labs is closed.** The Fasting timer and Household sharing are gone, and anything you logged in them stays in your save file. Everything else from Life Labs had already joined Life.

## Vestige 0.7.2 — Dec 8, 2026
*Your body, recipes from a link and a barcode scanner* · Life

### Food and body
- **Your body.** Food and Meals became one page. It shows body fat (from a tape measure, using the U.S. Navy method), BMI, waist to height, a healthy weight range, your daily burn and your pace toward a goal. After about 3 weeks of logging, it works out your real burn from how your weight moved.
- **A more accurate target.** Once Life knows your body fat, your calorie target starts from your lean mass instead of just height and weight. A heads-up shows if you're losing more than 1% of your weight a week.
- **Protein to go, opened up:** a bar each for protein, carbs, fat, fiber and sodium with what's left, where today's calories came from, and high-protein foods to reach for.
- **Faster logging:** copy yesterday's meals, log saved meals in one tap, and see a target that learns from how your weight moves.

### Recipes and meals
- **Recipes from a link:** paste a recipe's web address and it's saved with its name, servings, time, ingredients, steps and calories. Only the link goes to your own relay, which reads what the site publishes and sends back just that.
- **Meal planning:** calories on every recipe with ingredients, **Food and money** on This week, and grocery items sorted by aisle.

### Barcode scanning
- Scan barcodes next to Quick add and in Add food. Only the barcode number is looked up (in Open Food Facts), and the scanner works offline otherwise.
- **A scanner that reads small packages.** It reads tiny, sideways and upside-down codes, handles short 8-digit codes correctly, zooms to 2× when your camera allows it, has a light button, and can read a full-resolution photo instead. It never freezes while it looks up a code, and it tells you what to try if it can't find one.

### Habits
- **Kinder habits:** rest days that keep your streak, and habits like “3 times a week”. Your week in review shows calories, weight, habits and food spending.
- Every Life tool was checked by automated tests with numbers worked out by hand, and they run on every update.

## Vestige 0.7.1 — Dec 8, 2026
*Life joins the app* · Money + Life

### Life · New
- **Life is here,** in its own section of the sidebar. **Today** shows calories left, what you've eaten, water, tonight's dinner, and today's habits and to-dos.
- **Food:** a log by meal with a quick-add box (“2 eggs breakfast”), about 5,400 everyday foods from the USDA's FoodData Central with real portions, your own foods first in search, a daily calorie and protein target worked out from a few questions, weight with a trend chart, and water by the cup.
- **Meals:** a week of dinners, recipes with calories per serving you can log in one tap, and a grocery list. **Habits and to-dos:** habits for the days you pick with streaks, and to-dos that turn red when late.
- **Life reminders on your phone** for habits you haven't checked off and to-dos that are due. Names are locked on your phone before they go to your relay, like bill names.
- Everything is stored in your save file with the rest of your data, synced the same way, and each person in the file has their own Life. The food list is saved with the app, so Life works offline.

### Money · Changed
- **A new sidebar order:** your money pages, then Labs, then Life and Life Labs, with Settings on its own at the bottom. **One Settings** covers everything, with a Life tab to show or hide Life, set your target and manage reminders.
- Money and Life patch notes got separate views.

## Vestige 0.7.0 — Dec 8, 2026
*Bill reminders on your phone* · Money

### New
- **Phone notifications.** Turn them on from More → Phone notifications for a lock-screen reminder when a bill is due. Your relay sends them and learns almost nothing: only when to ping you and how many bills.
- **Bill names and amounts in notifications,** like “Electric $142.00 is due tomorrow.” They're locked on your phone with a key that never leaves it, so your relay can't read them. Prefer less? Pick bill names only, or just how many.
- **Pick the time and the days:** any hour from 6 AM to 10 PM, 3 days before, the day before, on the day, or the day after if a bill isn't marked paid. Bills in a grace period don't get the past-due one.
- **Preview my next reminder** sends your next real reminder now, worded exactly as it will be. **A red number on the app icon** shows how many bills are due tomorrow, due today or past due.

### Changed
- Notification titles say what they're about (Due tomorrow, Due today, Past due).
- Four new fonts, all built in so they work offline: Figtree (the new default), Manrope, Plus Jakarta Sans and Lexend.

## Vestige 0.6.1 — Dec 7, 2026
*One look, and a tidier Home* · Money

### New
- **Set aside from this paycheck.** When you log a paycheck, choose a savings goal and an amount that goes to it.
- **Take-home on the hours screen:** type what actually reached your bank and that paycheck uses it.
- **Savings on Home:** the In checking card has a second side with your total in savings and each savings goal.

### Changed
- **A single dark look** with soft accent colors. Today became Home, and Goals & debts became Progress.
- **Home has one checking number.** Tap it to update your balance. **Budget was redone** with a summary card of what's left and your month's plan. Paychecks fold so only the next one is open. Net worth rows open to the real items behind them. Reports has a spending summary and a Month / Year switch.
- **Budget categories say how they're doing,** showing what's left or how much you're over. Late bills are red. Lists you tap to open line up as one rounded panel.
- Hidden amounts show as $•••• in their own size. A banner at the top names a new version when one is ready. Pop-ups fit the window. Setup no longer marks any bill paid for you.

### Fixed
- iPhone tidy-ups: the Bills calendar legend shows every dot, and amounts in opened rows look right.

## Vestige 0.6.0 — Dec 7, 2026
*Labs tools join the app, and Bills by payday* · Money

### New
- **Six Labs tools moved into the app:** Quick-add favorites on Home, Check all accounts, Something looks off (duplicate charges, new places, regular charges that changed), Days of cushion, Cost to be me, and Year-to-date pay.
- **Bills is laid out by payday.** This month's bills run in date order with each payday as a marker, showing what's left. Each bill has an icon, category, status, amount and due date in one slim row, with Mark paid and Edit on each row.

## Vestige 0.5.1 — Dec 7, 2026
*Pay-later limits and a Security page* · Money

### New
- **A Security page** says what protects your data, how it's tested and how to report a problem.
- **Pay-later spending limits** for Afterpay, Sezzle and Purchase Power. Rename each one, tap a card to open its purchases, and Quick add checks off payments (type “sezzle 162.50 today”).
- **Preview sample data** shows a sample household while your own data waits safely, and a new app icon went in.

### Polish and security
- Every page was checked on desktop and phone so cards line up, big numbers shrink to fit their tile, and the Text size switch fits on phones.
- GitHub's CodeQL scanner now checks the code on every change. Its first scan flagged 16 possible issues, and all were fixed.

## Vestige 0.5.0 — Dec 4, 2026
*Hourly or salary, and Bills on a calendar* · Money

### New
- **How do you get paid?** Setup asks whether you're paid by the hour or a salary. With a salary, logging a paycheck only asks what reached your bank. You can switch anytime in Settings → Accounts & pay.
- **Bills has a List / Calendar switch.** The calendar shows the month with paydays, bills, payment plans and to-dos.
- **More Labs tools:** Steadier deductions, Swipe review, Something looks off, Cost to be me, Days of cushion, Balance check-in, Lean-paycheck plan, Money coming back, Year-to-date pay and Paystub details.

### Changed
- **Dark only,** with a choice of Light, Dim or Dark and an accent. The big card on Home is a dark slab in every theme.
- No more white flash while the app opens.

### Fixed
- Icons in the Paychecks list sat off-center in their tiles. Every icon in the app was checked and is now centered.

## Vestige 0.4.1 — Dec 2–3, 2026
*Sync between devices and a security pass* · Money

### New
- **Sync between devices** (Settings → Save & backup). Pair once with a 16-character phrase, and changes show up on your other devices within seconds. Your data is locked on the device before it leaves.
- **Paychecks** is a new tab under Plan: each paycheck, the bills due before the next one, and what's left.
- **Closed accounts:** tick “This account is closed” and its history stays in Activity.
- **Was I paid right?** and **Pick up a shift?** arrived in Labs.

### Changed
- Debt plan moved to the bottom of Goals & debts, and Money health checkup moved to the bottom of Reports. Bills on the phone are compact rows with a round tick to mark paid.
- Pages stretch with the window, so wide screens no longer have empty space down the sides.

### Security and reliability
- Names, bank descriptions and file contents can never run as code, and the page only runs its own script.
- A damaged or tampered backup, save file or synced copy is refused before it can touch your data. If a page can't load, it shows a short message with ways back instead of going blank.
- Exported spreadsheets can't run formulas hidden in text, and other websites can't show the app inside their own page.

## Vestige 0.4.0 — Dec 1, 2026
*The relaunch* · Money

### What it is
- **Plan by paycheck:** every paycheck gets a job, with its bills, your everyday budget, your goals and what's left.
- **Safe to spend** on Home: what's in checking, minus bills before payday and goal set-asides, with a 60-day forecast.
- **Paychecks from your hours:** log regular, overtime and holiday hours, confirm the deposit, and it learns your deductions.
- **Bills that fit real life:** grace periods, paid ahead, payment arrangements, amounts that change month to month, subscriptions you can pause, and pay-later plans.
- **Budget, goals and debts:** category limits, savings goals, a debt payoff plan, net worth and reports. Bank CSV import with rules, a review step and duplicate protection.
- **You and a partner in one save file,** with split bills.
- **Your data stays yours:** everything lives on your device, in a save file you choose, optionally password-protected.

### Changed
- About and Patch notes are at the bottom of every page. Activity moved into Today, so Plan is By paycheck, Budget, Bills and Calendar.
- The first life planner was taken out of the app. Anything entered there stays in your save file.

## Vestige 0.3.1 — Dec 1, 2026
*Hours-based pay, grace periods and paid-ahead bills* · Money

### New
- **Paychecks rebuilt around your hours.** Set an hourly rate, usual hours and an overtime rate. Log a paycheck with regular, overtime and holiday hours plus other pay before taxes. Your deductions are learned from your last 4 paychecks, and upcoming paychecks use your usual hours.
- **Overtime and extra pay** can be added to one paycheck without changing your schedule.
- **Grace periods:** a bill can be due on the 1st but fine any time that month. It shows “Grace period · pay by Dec 31” in a calm color, then “Late since Dec 31” if it goes unpaid.
- **Paid ahead:** mark a bill as paid through a later month, and it covers each month in the range.

### Fixed
- Logging a paycheck no longer makes Safe to spend drop it while your balance doesn't have it yet. Year in review no longer crashes for a year with income but no spending.

## Vestige 0.3.0 — Nov 23, 2026
*An Apple-style look* · Money + Life

### Changed
- Several visual overhauls were tried over this stretch, and a few were set aside. The one that stayed has the system font (San Francisco on iPhone and Mac) with big bold titles, a grouped gray background with white rounded cards, and true black dark mode.
- Money was blue and Life was orange, with a segmented Money / Life switch, a frosted top bar on desktop and a docked, frosted tab bar with a round + button on phones.

## Vestige 0.2.1 — Nov 22, 2026
*Safety copies, install and update notices* · Money + Life

### New
- **Automatic safety copies:** before an update, a bank import, a restore or opening a save file, a copy of all your data is saved quietly, and the last six are kept.
- **Update notice:** the hosted app checks for new versions and shows Refresh / Later, instead of switching under you.
- **Install from your menu** with one tap where the browser supports it, with steps for iPhone, Android, Mac and Windows.
- **Reminders:** a backup reminder if you've never made one or haven't in a week, and an iPhone Home Screen reminder when the app is open in a regular Safari tab.

### Changed
- The welcome screen covers both halves of the app and offers “Just the life planner for now.”

## Vestige 0.2.0 — Nov 22–23, 2026
*A first life planner* · Life

### New
- **To-dos, dates, habits and notes:** type “call dentist friday” or “trash every tuesday” and it sets the date and repeat. Birthdays, renewals and appointments with reminders, habits with streaks, and searchable notes.
- **Home:** an emergency binder, an inventory with warranties and a printable claim list, chores with points and rewards for kids, meals with a grocery list, and a coffee dial-in log.
- **Life:** a shift planner with rotations, a one-line-a-day journal, a Sunday reset routine and gift lists with paycheck set-asides.
- **A Money / Life switch** in the top bar, so each side has its own pages and remembers where you left off.

### Note
- This first planner was later set aside. Life was rebuilt around food, meals and habits (see 0.7.1), and what you entered stayed safe in your save file.

## Vestige 0.1.0 — Nov 18, 2026
*Every paycheck gets a job* · Money

### New
- **Payday checklist** on the paycheck you're in: log the paycheck, update your balance, pay this paycheck's bills, move your goal share and know your spending money.
- **Move a bill to another paycheck,** with a warning if that paycheck can't cover it. **Carry over** adds what was left from the last paycheck (or subtracts an overage).
- **Planned vs. actual:** finished paychecks show how it went, with pay, bills, everyday spending and goals side by side.
- **A version number and What's new,** a fresher-balance reminder after 3 days, and sorting several items into a budget category at once.

### Changed
- Save files and backups record which version wrote them, and an older copy asks before loading a newer file.
- “Free to spend this month” replaced “Not given a job yet,” and about 30 KB of old, unused code was removed.

## Vestige 0.0.3 — Nov 16–17, 2026
*Partners, split bills and steadier balances* · Money

### New
- **Partner profile:** switch between you and your partner from the name pill in the top bar, each with their own accounts, bills, budget, goals and transactions.
- **Split bills** (like 60/40), **pay off a debt in full** in a chosen month, and **debt notes** for who to contact.
- **Bills that change each month** are planned with an estimate. **Buy now, pay later** purchases and **pausing subscriptions** got their own sections.
- **By paycheck, one at a time,** with chips to jump between paychecks, and **Fit to window** on big screens. Settings was reorganized into five tabs.

### Changed
- **Mark paid is just a checkmark.** Balances only change when you update them, so your balance always matches your bank. Net worth counts your checking, savings and card balances automatically.
- Bank imports link to bills you ticked off, so the real charge is counted once, as “Paid (bank)”.

### Fixed
- Safe to spend and the 60-day forecast disagreed on payday, and the paycheck plan subtracted bills already paid from an earlier paycheck.
- Imported paychecks were counted twice when one was also logged by hand, and imports showed “Transfer” on rows that were uncategorized. The calendar skipped paydays earlier in the month.
- Year in review shows the right average per day, and “Best month” no longer shows a negative month.

## Vestige 0.0.2 — Nov 14–15, 2026
*A cleaner look and more pages* · Money

### New
- Clearer, higher-contrast colors that are easier to read, and a top bar layout with a calmer, neutral color scheme.
- **Payment arrangements** on bills: a new due date or amount, shown alongside the original.
- Paychecks, net worth and reports pages, bank history, a calendar of paydays and bills, a balance forecast, and notes and receipt photos on transactions.

## Vestige 0.0.1 — Nov 14, 2026
*The first build* · Money

### New
- A single file you double-click, with no install and no account.
- A Today overview, transactions you enter yourself, a monthly budget, bills with due dates, and savings goals and debt payoff.
- Backup and restore to a file.
