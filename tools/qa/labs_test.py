#!/usr/bin/env python3
"""Labs checks: every Money and Life Labs tool, with numbers worked out by hand.

Opens the app in a real browser (Chromium through Playwright), loads sample data, and runs each tool's math
against answers worked out separately in the comments below. Also opens every Labs page on a computer-sized
and a phone-sized window and fails on any script error.

  pip install playwright && python3 -m playwright install chromium
  python3 tools/qa/labs_test.py            # exits 1 if anything fails
  CHROME=/usr/bin/google-chrome python3 tools/qa/labs_test.py   # use an installed Chrome instead
"""
import asyncio, functools, http.server, json, os, sys, threading
from playwright.async_api import async_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site")
PORT = 8799

# Each check is JavaScript that returns [ok, detail]. It runs after sample data is loaded, in a fresh page.
CHECKS = {
  # ---------------- Money Labs ----------------
  # Answers copied from NHTSA's real replies. Typos stop before anything is sent; horsepower and fuel type never reach the data; an existing car keeps what's typed.
  "Garage: VIN lookup fills in the car and stops typos": """(async () => {
    const real = window.fetch, sent = [], rep = {'1HGCM82633A004352': {Make: 'HONDA', Model: 'Accord', ModelYear: '2003', Trim: 'EX-V6', BodyClass: 'Coupe', Doors: '2', DisplacementL: '2.998832712', EngineCylinders: '6', EngineConfiguration: 'V-Shaped', EngineHP: '240', FuelTypePrimary: 'Gasoline', TransmissionStyle: 'Automatic', TransmissionSpeeds: '5', PlantCity: 'MARYSVILLE', PlantState: 'OHIO', PlantCountry: 'UNITED STATES (USA)', ErrorCode: '0'}};
    window.fetch = async u => { if (!/nhtsa/.test(u)) return real(u); sent.push(u); const d = rep[u.split('/').pop().split('?')[0]] || {Make: '', ErrorCode: '8'}; return {ok: true, status: 200, json: async () => ({Results: [d]})}; };
    const f = $('#mform'), n = LBA('cars').length, wait = () => new Promise(r => setTimeout(r, 60)), go = async v => { f.elements.vin.value = v; f.elements.vin.dispatchEvent(new Event('input')); f.requestSubmit(); await wait(); };
    actions.garVin(''); await go('1HGCM82633A004353'); const typo = sent.length === 0 && /add up/.test(f.elements.vin.validationMessage); await go('1HGCM82633A0O4352'); const letter = sent.length === 0 && /letters I, O/.test(f.elements.vin.validationMessage); await go('JHMCM82633A004352'); const none = sent.length === 1 && /nothing for that VIN/.test(f.elements.vin.validationMessage) && !$('#mok').disabled;
    await go('1hgcm 82633-a004352'); const rev = !!f.elements.c_year; f.requestSubmit(); const c = LBA('cars').find(x => x.vin === '1HGCM82633A004352'), t = JSON.stringify([c.year, c.make, c.model, c.engine, c.specs, c.specX, c.specNotes]), sp = c && c.specX.map(x => x.l + '=' + x.v).join('|'); const ok = c && [c.year, c.make, c.model, c.engine].join() === '2003,Honda,Accord,3.0L V6' && sp === 'Trim=EX-V6|Body=Coupe, 2 doors|Transmission=5-speed automatic|Built in=Marysville, Ohio, United States' && !/240|Gasoline/.test(t);
    const van = LBA('cars')[0], was = van.engine; actions.garVin(van.id); await go('1HGCM82633A004352'); const warns = /for a 2003 Honda Accord/.test($('#mbody').textContent); $('#modal').close(); window.fetch = real;
    const F = vinShape({Make: 'FORD', Model: 'Fiesta', ModelYear: '2016', Trim: 'SE', EngineHP: '197', DisplacementL: '1.6', EngineCylinders: '4', EngineConfiguration: 'In-Line', EngineModel: '1.6L Ti-VCT Premium Fuel', FuelTypePrimary: 'Flexible Fuel Vehicle (FFV)', BodyClass: 'Hatchback/Liftback/Notchback', Doors: '5', ErrorCode: '1,400'}, 'X'), fi = F.car.engine === '1.6L 4-cylinder' && F.warn && !/197|Flex|Premium/.test(JSON.stringify(F));
    return [typo && letter && none && rev && ok && warns && van.engine === was && fi && LBA('cars').length === n + 1, {typo, letter, none, rev, ok, t, sp, warns, fi}]; })()""",
  # Deleting pasted info leaves typed specs, hand-made services and cost history alone, and Undo brings it all back.
  "Garage: pasted info deletes in one go": """(() => {
    view = 'garage'; render(); const id = LBA('cars')[0].id, C = () => LBA('cars').find(c => c.id === id), f = $('#mform'), n = C().sched.length, h = C().log.length, tires = C().specs.tires, none = !document.querySelector('[data-act=garPasteClear]');
    actions.garPaste(id); f.elements.t.value = 'Power: 120 hp\\nSpark plugs: SP-532\\n150,000 miles: timing belt\\nThe ST differs from this.'; f.requestSubmit(); f.requestSubmit(); const full = JSON.stringify(C()), added = C().sched.length === n + 1 && C().specs.plugs === 'SP-532' && C().specX.length === 1 && !!C().specNotes;
    render(); document.querySelector('[data-act=garPasteClear]').click(); f.requestSubmit(); const c = C(), gone = c.sched.length === n && !c.specs.plugs && !c.specX && !c.specNotes && c.specs.tires === tires && c.log.length === h; document.querySelector('#toastUndo').click();
    return [none && added && gone && JSON.stringify(C()) === full, {none, added, gone}]; })()""",
  # Copied answers bring their sources along in several shapes; none may reach the data, and real values must survive.
  "Garage: source links in a pasted answer are left out": """(() => {
    const T = ['Engine: 1.6L Ti-VCT 4-cylinder (jdpower.com)', 'Power: 120 hp at 6,350 rpm edmunds.com +1', 'Torque: 112 lb-ft at 5,000 rpm [Edmunds](https://www.edmunds.com/ford/fiesta/2016/)', 'MPG: about 27 city / 35–37 highway', 'cars.com +1', ', depending on version', 'Drive: front-wheel ([edmunds](https://www.edmunds.com/x), [cars.com](https://www.cars.com/y))', 'Transmission: 5-speed manualjdpower.com', 'Oil filter: [Motorcraft FL-910S](https://parts.ford.com/p)', 'Oil: 4.3 qt of 5W-20 https://libble.eu/ford?page=0247', 'www.kbb.com', '10,000 miles or 1 year: oil and filter, tire rotation manualsdir.com', '150,000 miles: timing belt (from the 2012 manual) (manualsdir.com)', 'Weight: 2,537 lb hatchback, 2,578 lb sedan'].join('\\n'), R = carParse(T);
    const got = R.specs.map(s => (s.key || s.label) + '=' + s.v).join('|') + '#' + R.svc.map(s => s.name + '/' + s.miles + '/' + s.note).join('|') + '#' + R.notes.map(n => n.t).join('|');
    return [got === 'Engine=1.6L Ti-VCT 4-cylinder|Power=120 hp at 6,350 rpm|Torque=112 lb-ft at 5,000 rpm|MPG=about 27 city / 35–37 highway, depending on version|Drive=front-wheel|Transmission=5-speed manual|oilFilter=Motorcraft FL-910S|oil=5W-20|oilQty=4.3 qt|Weight=2,537 lb hatchback, 2,578 lb sedan#Oil and filter change/10000/|Tire rotation/10000/|Timing belt/150000/from the 2012 manual#', {got}]; })()""",
  # One paste holds specs, intervals and prose. Existing services keep their last done date; Undo puts the car back exactly.
  "Garage: a pasted answer sorts into specs, service and notes": """(() => {
    const T = ['Specs', '- Power: 120 hp at 6,350 rpm', '- Oil: 4.3 qt of 5W-20', '- Brake fluid: DOT 4 LV', '- Warranty: 3 years / 36,000 miles', '10,000 miles or 1 year, whichever is first: oil and filter, tire rotation', '100,000 miles: coolant and spark plugs', '150,000 miles or 10 years: timing belt (check by VIN)', 'Every 30k miles:', '- Replace engine air and cabin air filters', 'Rotate tires every 7,500 miles', '**Timing belt:** It may be due. The 2015 manual cuts another service to 30,000 miles.', 'What is the mileage?'].join('\\n'), R = carParse(T);
    const svc = R.svc.map(s => [s.name, s.miles, s.months, s.on ? 1 : 0].join('/')).join('|'), sp = R.specs.map(s => (s.key || s.label) + '=' + s.v).join('|');
    const okP = svc === 'Oil and filter change/10000/12/1|Tire rotation/10000/12/1|Coolant/100000//1|Spark plugs/100000//1|Timing belt/150000/120/1|Engine air filter/30000//1|Cabin air filter/30000//1|Tire rotation/7500//0' && sp === 'Power=120 hp at 6,350 rpm|oil=5W-20|oilQty=4.3 qt|Brake fluid=DOT 4 LV|Warranty=3 years / 36,000 miles' && R.notes.length === 2 && !R.notes[1].on;
    view = 'garage'; render(); const id = LBA('cars')[0].id, C = () => LBA('cars').find(c => c.id === id), was = JSON.stringify(C()), f = $('#mform'), oil = C().sched.find(t => /^Oil/.test(t.name)).lastDate; actions.garPaste(id); f.elements.t.value = T; f.requestSubmit(); f.requestSubmit();
    const c = C(), o = c.sched.filter(t => /^Oil/.test(t.name)), okS = !$('#modal').open && o.length === 1 && o[0].miles === 10000 && o[0].lastDate === oil && c.specs.oil === '5W-20' && c.specs.tires === '235/65R17' && c.specX.length === 3 && /may be due/.test(c.specNotes); document.querySelector('#toastUndo').click();
    return [okP && okS && JSON.stringify(C()) === was, {svc, sp, okP, okS, notes: R.notes}]; })()""",
  # Quick add food: 176 cal per 100 g, so 200 g = 352 and 6 oz (170.1 g) = 299. Typed calories win. "And" splits only when both halves are found.
  "Quick add food: weights, slices, sizes, typed calories and two foods": """(() => {
    const f = q => lpQuickAll(q).map(p => p.hit ? [p.qty, p.hit.x.cal] : null), n = q => lpQuickAll(q).map(p => p.hit && p.hit.x.name).join(' | '), got = {g: f('200 g chicken breast'), oz: f('6 oz chicken breast'), cal: f('sandwich 450'), eggs: f('2 eggs'), bread: f('2 slices of bread'), fries: f('large fries'),
      two: n('big mac and large fries'), cfa: n('I had an egg white grill from chick fila'), mac: n('mac and cheese'), nuts: f('12 almonds'), junk: f('eggs and xyzzy')};
    const ok = String(got.g) === '1,352' && String(got.oz) === '1,299' && String(got.cal) === '1,450' && String(got.eggs) === '2,72' && String(got.bread) === '2,75' && got.fries[0] && got.two === "Big Mac (McDonald's) | French Fries, Large (McDonald's)" && got.cfa === 'Egg White Grill (Chick-fil-A)' && /^Macaroni/.test(got.mac) && !got.mac.includes('|') && got.nuts[0] === null && got.junk[0] === null;
    view = 'lifefood'; lpDay = todayISO(); render(); const L = () => (LP().log[lpDay] || []).length, a = L(); document.querySelector('#lpQIn').value = 'big mac and large fries'; document.querySelector('#lpQbar').requestSubmit(); const b = L(); document.querySelector('#toastUndo').click();
    return [ok && b === a + 2 && L() === a, {...got, a, b, c: L()}]; })()""",
  # A $3,080 paycheck logged by hand: a $200 payroll deposit is separate income; a $3,000 one is the same check, swapped with a notice, and Undo keeps both.
  "Paychecks: only a deposit of about the same size replaces one you logged": """(async () => {
    const base = JSON.stringify(S), d = S.pay.anchor, run = async (amount, desc) => { S = migrate(JSON.parse(base)); S.transactions = S.transactions.filter(t => t.payday !== d); S.transactions.push({id: 'hand', type: 'income', date: d, payday: d, amount: 3080, desc: 'Paycheck', acct: 'checking'}, {id: 'bank', type: 'income', date: d, amount, desc, src: 'bank', acct: 'checking'}); save(); await new Promise(r => setTimeout(r, 150)); return S.transactions.some(t => t.id === 'hand'); };
    const side = await run(200, 'SIDEJOB PAYROLL'), same = await run(3000, 'ACME PAYROLL'), msg = document.querySelector('#toast').textContent; document.querySelector('#toastUndo').click(); const back = ['hand', 'bank'].every(i => S.transactions.filter(t => t.id === i).length === 1); save();
    return [side && !same && /3,000/.test(msg) && back && S.transactions.some(t => t.id === 'hand'), {side, same, msg, back}]; })()""",
  # 40 h x $18 = $720. Taking home $597 is 17.08% out, not the 20% guess. A kept estimate teaches nothing; a real $612 (15%) does; a bank deposit keeps the hours.
  "Paychecks: deductions follow the take-home you type, not the guess": """(async () => {
    const f = $('#mform'), set = (n, v) => { f.elements[n].value = v; f.elements[n].dispatchEvent(new Event('input')); }, wait = () => new Promise(r => setTimeout(r, 120)), today = todayISO(), d1 = addDays(today, 1), d2 = addDays(today, 8);
    S.payType = 'hourly'; S.payHours = {}; S.transactions = S.transactions.filter(t => t.type !== 'income'); S.pay = {freq: 'weekly', anchor: d1, amount: 576, d2: 15};
    const fresh = () => S.shifts = {rate: 18, regHours: 40, otMult: 1.5, holMult: 1.5, wh: 20, on: true};
    fresh(); save(); const guess = basePay();
    actions.shiftSetup(); set('net', '597'); const live = f.elements.wh.value; f.requestSubmit(); await wait(); const a = [basePay(), whShow()];
    fresh(); actions.paySetup(); set('amount', '597'); f.requestSubmit(); await wait(); const b = [basePay(), whShow()];
    fresh(); actions.paySetup(); set('amount', '900'); f.requestSubmit(); const refused = $('#modal').open && whPct() === 20; $('#modal').close();
    payExtraModal(d1); set('net', '597'); const label = $('#pxTotal').textContent; f.requestSubmit(); await wait(); const c = whShow();
    S.payHours = {}; fresh(); logPayModal(d1); f.requestSubmit(); await wait(); const echo = learnedWh().n, est = S.transactions.some(t => t.payday === d1 && t.est);
    logPayModal(d2); set('amount', '612'); f.requestSubmit(); await wait(); const real = [learnedWh().n, whShow()];
    S.transactions.push({id: 'bk', type: 'income', date: d2, amount: 597, desc: 'ACME PAYROLL', src: 'bank', acct: 'checking'}); save(); await wait(); const bk = S.transactions.find(t => t.id === 'bk'), kept = bk.payday === d2 && bk.gross === 720 && whShow() === 17.1;
    actions.shiftSetup(); set('wh', '19'); f.requestSubmit(); await wait(); const typed = whPct();
    actions.shiftSetup(); set('rate', '19.10'); f.requestSubmit(); await wait(); const raise = [whPct(), basePay()];
    const ok = guess === 576 && live === '17.1' && String(a) === '597,17.1' && String(b) === '597,17.1' && refused && /17\\.1%/.test(label) && c === 17.1 && echo === 0 && est && String(real) === '1,15' && kept && typed === 19 && String(raise) === '19,618.84';
    return [ok, {guess, live, a, b, refused, label, c, echo, est, real, kept, typed, raise}]; })()""",
  "What if: no date shows a message, and the counts match the checklists": """(() => {
    view = 'plans'; pnTab = 'whatif'; rpOpen = ''; render(); document.querySelector('[data-act=rpGo]').click(); const msg = document.querySelector('#toast').textContent, el = document.querySelector('#rpStart'), bad = !el.validity.valid; el.value = '2027-02-03'; el.dispatchEvent(new Event('input')); document.querySelector('[data-act=rpGo]').click(); const shown = !!document.querySelector('.rp-hero');
    rpOpen = RP().plans[0].id; render(); const nums = q => [...document.querySelectorAll(q)].map(x => (x.textContent.match(/(\\d+)(?= handled)|\\d+$/) || ['0'])[0]).join(), a = nums('.rp-chip'), b = nums('.rp-shead .muted');
    return [/Pick a date/.test(msg) && bad && el.validity.valid && shown && a === b, {msg, bad, shown, a, b}]; })()""",
  "Sample data: font, color, tabs and text size still change": """(() => {
    S = freshData(); S.setupDone = true; S.transactions.push({id: 'mine', type: 'expense', date: todayISO(), amount: 1, desc: 'mine', catId: ''}); save(); previewOn(); view = 'settings'; const d = document.documentElement; [['font', 'figtree'], ['tone', 'rose'], ['tabs', 'classic']].forEach(([k, v]) => { const b = document.createElement('button'); b.dataset[k + 'Set'] = v; document.body.appendChild(b); b.click(); b.remove(); });
    const look = [d.dataset.font, d.dataset.tone, d.dataset.tabs].join(), z = document.createElement('button'); z.dataset.tsize = '1.25'; document.body.appendChild(z); z.click(); z.remove(); const size = localStorage.getItem(TSIZE_KEY); S.transactions.push({id: 'pv', type: 'expense', date: todayISO(), amount: 1, desc: 'pv', catId: ''}); save(); const safe = !localStorage.getItem(KEY).includes('"pv"'); previewOff();
    return [!PREVIEW && look === 'figtree,rose,classic' && size === '1.25' && safe && S.transactions.length === 1, {look, size, safe, n: S.transactions.length}]; })()""",
  "Bills: spaces aren't a name, and a pause that starts later says so": """(() => {
    const n = S.bills.length, m = S.plans.length, f = $('#mform'); actions.addBill(); f.elements.name.value = '   '; f.elements.amount.value = '5'; f.requestSubmit(); const a = S.bills.length === n && $('#modal').open; f.elements.name.value = 'QA'; f.elements.name.dispatchEvent(new Event('input')); f.requestSubmit(); const ok = S.bills.length === n + 1;
    actions.addPlan(); f.elements.name.value = '  '; f.elements.total.value = '10'; f.elements.amount.value = '5'; f.requestSubmit(); const p = S.plans.length === m; $('#modal').close();
    const b = S.bills.find(x => x.name === 'Netflix'); b.pause = {from: addMonths(thisMonth(), 1), until: null}; save(); view = 'bills'; render(); const t = document.querySelector('#view').textContent, says = /Pauses \\w+/.test(t) && !!document.querySelector('[data-act=resumeBill]'); actions.resumeBill(b.id);
    return [a && ok && p && says && !b.pause && !(b.pauseLog || []).length, {a, ok, p, says}]; })()""",
  # Sleep in two steps: bed 10:45 pm, up 6:15 am = 7.5 h on the morning's date; plus midnight, a fixed bedtime, a forgotten wake-up, a future time and an unstarted night.
  "Sleep: bed and wake times turn into the right night": """(() => {
    const at = (d, h, m) => new Date(2026, 11, d, h, m).getTime(), a = slNight('22:45', '06:15', at(20, 22, 45), at(21, 6, 15)), b = slNight('00:30', '07:00', at(21, 0, 30), at(21, 7, 0)), c = slNight('23:30', '06:30', at(20, 22, 45), at(21, 6, 30)),
      late = slNight('22:45', '06:00', at(18, 22, 45), at(21, 12, 0)), soon = slNight('22:45', '08:00', at(20, 22, 45), at(21, 6, 0)), none = slNight('23:00', '06:30', 0, at(21, 7, 0)), day = slNight('08:00', '15:30', at(21, 8, 0), at(21, 15, 30));
    const ok = a.hrs === 7.5 && a.date === '2026-12-21' && a.bed === '10:45 pm' && a.wake === '6:15 am' && b.hrs === 6.5 && b.date === '2026-12-21' && c.hrs === 7 && late.hrs === 7.3 && late.date === '2026-12-19' && soon.err === 'wake' && none.hrs === 7.5 && none.date === '2026-12-21' && day.hrs === 7.5;
    return [ok, {a, b, c, late, soon, none, day}]; })()""",
  # Goal rings: $1,200 due in 3 months with $300 saved, $100 of it this month. This month's share = (1200 - 200) / months left, so $100 / that.
  "Goal rings: saved overall and this month match hand math": """(() => {
    const ym = thisMonth(), g = {id: 'qa1', type: 'save', name: 'QA goal', target: 1200, current: 300, date: addMonths(ym, 3) + '-15', log: [{date: ym + '-01', amount: 100}]}; S.goals.push(g); view = 'goals'; render();
    const need = Math.round(1000 / Math.max(1, monthsBetween(ym, g.date.slice(0, 7))) * 100) / 100, ring = k => { const c = document.querySelector('[data-ring="qa1' + k + '"]'); return c ? Number(c.dataset.p) : 0; };
    const add = document.querySelectorAll('.gr-add').length === 1, gone = !/What would it take/i.test(document.querySelector('#view').innerText);
    return [Math.abs(ring('o') - .25) < 1e-9 && Math.abs(ring('i') - Math.min(1, 100 / need)) < 1e-9 && add && gone, {o: ring('o'), i: ring('i'), need, add, gone}]; })()""",
  # Rewind's arrows: with one purchase 14 months back, the back arrow reaches that month and stops, Year covers its whole year, and forward returns to now.
  "Rewind: the arrows reach the first month logged and come back": """(() => {
    const ym = addMonths(thisMonth(), -14), a = d => document.querySelector('.rw-step [data-id="' + d + '"]'), t = () => document.querySelector('.rw-when h2').textContent; S.transactions.push({id: 'qaRw', type: 'expense', date: ym + '-09', amount: 40, catId: S.categories[0].id, desc: 'QA'});
    rwTab = 'story'; rwPer = 'month'; rwYm = ''; view = 'rewind'; render(); const start = a(1).disabled && !a(-1).disabled; let n = 0; while (!a(-1).disabled && n < 40) { a(-1).click(); n++; }
    const first = t() === monthLabel(ym, {month: 'long', year: 'numeric'}), R = rwRange('year'); document.querySelector('.rw-per [data-id="year"]').click(); const yr = t() === ym.slice(0, 4) && R.a === ym.slice(0, 4) + '-01-01' && R.b === ym.slice(0, 4) + '-12-31';
    document.querySelector('.rw-per [data-id="month"]').click(); let m = 0; while (!a(1).disabled && m < 40) { a(1).click(); m++; }
    return [start && n === 14 && first && yr && m === 14 && t() === monthLabel(thisMonth(), {month: 'long', year: 'numeric'}), {start, n, first, yr, m}]; })()""",
  # Phones: one icon row at a time, the page's own icons with a way back to the area's pages.
  "One icon row: a page's icons, the way back, and pages without icons of their own": """(() => {
    const names = q => [...document.querySelectorAll(q + ' .sn-tab')].map(b => b.textContent.trim()).join(), cl = c => document.body.classList.contains(c), tap = q => document.querySelector(q).click();
    view = 'health'; hlTab = 'today'; render(); const a = names('#subnavP'), h = cl('slide') && !cl('sec-up'); tap('#subnavP [data-id="eat"]'); const eat = [view, document.querySelector('#subnavP .on').textContent.trim()].join();
    tap('#subnavP .sn-back'); const back = cl('sec-up') && view === 'lifefood' && names('#subnavM') === 'Journal,Health,People'; tap('#subnavM [data-id="people"]'); const ppl = view === 'people' && !cl('sec-up') && names('#subnavP') === 'You,Soon,Circle,Year,Gifts,Visits,All';
    tap('.tabbar [data-view="budget"]'); const mon = view === 'budget' && cl('sec-up'); tap('#subnavM [data-id="bills"]'); const bl = view === 'bills' && !cl('sec-up') && names('#subnavP') === 'Money,Month,Subs,Pay later,Owed'; tap('.tabbar [data-view="budget"]'); const stay = view === 'bills' && cl('sec-up');
    S.goals = []; view = 'goals'; render(); const bare = !cl('slide') && !names('#subnavP') && /Bills/.test(names('#subnavM'));
    return [a === 'You,Today,Eat,Recipes,Habits,Body,Meds,Trends' && h && eat === 'lifefood,Eat' && back && ppl && mon && bl && stay && bare, {a, h, eat, back, ppl, mon, bl, stay, bare}]; })()""",
  "Swiping the icon row goes through every area and back around, and the page stays put": """(() => {
    const row = () => [...document.querySelectorAll('#subnavM .sn-tab')].map(b => b.dataset.id).join(), seen = []; actions.go('bills'); for (let i = 0; i < 5; i++) { secStep(1); seen.push(row()); } const stay = view === 'bills', around = secSee === 'Money' && document.querySelector('#pgName').textContent === 'Money';
    secStep(-1); const back = row() === 'dashboard,plans,rewind'; secStep(-1); document.querySelector('#subnavM [data-id="career"]').click(); const pick = view === 'career' && !document.body.classList.contains('sec-up') && !document.querySelector('.tab-more'), all = seen.join() === 'household,garage,vault,lifetoday,health,people,career,learn,play,dashboard,plans,rewind,budget,bills,transactions,goals,networth,reports';
    return [stay && around && back && pick && all, {seen, stay, around, back, pick}]; })()""",
  "Plus button: the same labeled choices everywhere, and each opens the right thing": """(() => {
    const bad = [], M = () => document.querySelector('#modal'), W = {tx: /Add transaction/, bill: /bill/i, goal: /goal/i, food: /Add to/, weight: /weigh/i, sleep: /sleep|bed|night/i};
    for (const v of ['dashboard', 'bills', 'health']) for (const k in W) { actions.go(v); document.querySelector('.tab-add').click(); const n = document.querySelectorAll('#plusMenu button').length; document.querySelector('#plusMenu [data-id="' + k + '"]').click(); if (k === 'goal') document.querySelector('#plusMenu [data-id="save"]').click(); if (n !== 8 || document.querySelector('#plusMenu') || !M().open || !W[k].test(M().innerText) || /undefined/.test(M().innerText)) bad.push(v + '/' + k + ': ' + n + ' ' + (M().open ? M().innerText.slice(0, 60) : 'nothing opened')); if (M().open) M().close(); }
    actions.go('bills'); const w = LP().water[todayISO()] || 0; actions.plusMenu(); document.querySelector('#plusMenu [data-id="water"]').click(); const water = LP().water[todayISO()] === w + 1; actions.lpWater(-1); actions.plusMenu(); document.querySelector('#plusMenu [data-id="journal"]').click(); const jr = view === 'lifetoday' && document.activeElement.id;
    return [!bad.length && water && jr === 'jrNote', {bad, water, jr}]; })()""",
  # Icons on top: a page never hides a part, every icon has a part to go to, and tapping one swaps nothing out.
  "Page icons: everything stays on the page, and each icon has its part": """(() => {
    const bad = []; for (const v of [...Object.keys(PAGE_TABS), 'reports'].filter(v => !xtOn(v))) { actions.go(v); const V = document.querySelector('#view'), T = [...V.querySelectorAll(':scope > .pg-tabs button')], A = [...V.querySelectorAll('[data-pgs]')].map(e => e.dataset.pgs).sort().join(), gone = () => [...V.querySelectorAll(':scope > *, .pg-col > *')].filter(e => e.style.display === 'none').length;
      if (T.length < 2 || T.map(b => b.dataset.id).sort().join() !== A) bad.push(v + ': icons ' + T.map(b => b.dataset.id) + ' parts ' + A); const h = V.innerText.length; for (const b of T) { b.click(); if (!b.isConnected || gone() || V.innerText.length !== h || !b.classList.contains('on')) bad.push(v + '/' + b.dataset.id); } }
    return [!bad.length, {bad}]; })()""",
  # Home, Net worth, Journal and Career: each icon opens its own page, with something in it; the first is the page as it was.
  "Page icons: Home, Net worth, Journal and Career open pages of their own": """(() => {
    const bad = []; for (const v of Object.keys(XT)) { actions.go(v); const seen = new Set(); for (const [k] of XT[v]) { document.querySelector(`#view > .act-tabs [data-id="${k}"]`).click(); const V = document.querySelector('#view'), on = V.querySelector(':scope > .act-tabs > .on'), x = [...V.children].slice(1).map(e => e.innerText).join(' '); if (!on || on.dataset.id !== k || x.length < 60 || seen.has(x)) bad.push(v + '/' + k); seen.add(x); } actions.go(v); if (xtTab(v) !== XT[v][0][0]) bad.push(v + ' start'); }
    return [!bad.length, {bad}]; })()""",
  "Brain dump, Threads, Let it go and Job hunt: things land where they belong, and undo puts them back": """(() => {
    const D = () => PN().dump, n = D().length, td = LP().todos.length, x = D()[0]; actions.go('dashboard'); actions.xt('dump'); actions.xtSort('todo|' + x.id); const sent = D().length === n - 1 && LP().todos.length === td + 1 && LP().todos.at(-1).text === x.text; document.querySelector('#toastUndo').click(); const back = D().length === n && D()[0].id === x.id && LP().todos.length === td;
    actions.xt('threads'); const h = () => document.querySelector('#thPanel h2').innerText, first = h(); document.querySelectorAll('.th-all .th-row')[1].click(); const next = h() !== first && document.querySelectorAll('.th-line').length === thWork().links.length;
    actions.go('lifetoday'); actions.xt('letgo'); const t = document.querySelector('#xtLg'); t.value = 'zzburnzz'; t.dispatchEvent(new Event('input', {bubbles: true})); save(); const kept = JSON.stringify(S).includes('zzburnzz') || Object.values(localStorage).some(v => String(v).includes('zzburnzz')); actions.go('dashboard'); const gone = xtLg === '';
    const j = CR().jobs.find(z => z.what === 'int'), cal = pnEvents(j.date.slice(0, 7)).some(e => e.name.includes(j.role)); actions.go('career'); const key = document.querySelector('#view').innerText.includes('Interview: ' + j.role);
    const p = pkgShape(JSON.parse(JSON.stringify(S))), shaped = p.career.jobs.length === CR().jobs.length && p.lp.good.length === LP().good.length && p.pn.dump.length === D().length, evil = pkgShape({career: {pay: [{date: '2026-01-01', amt: '<img>'}], jobs: [{stage: '<b>', date: 'x'}]}, lp: {good: [{date: 'bad'}]}}), safe = evil.career.pay[0].amt === 0 && evil.career.jobs[0].stage === '0' && !evil.lp.good.length;
    return [sent && back && next && !kept && gone && cal && key && shaped && safe, {sent, back, next, kept, gone, cal, key, shaped, safe}]; })()""",
  # Computers: the icon bar stays at the top on every page that has one, not just Home.
  "Icon bar stays on screen on every page": """(() => {
    if (innerWidth <= 860) return [true, 'phone']; const bad = [], n = []; for (const v of ['dashboard', 'plans', 'rewind', 'budget', 'bills', 'transactions', 'goals', 'networth', 'reports', 'household', 'garage', 'lifetoday', 'health', 'lifefood', 'liferecipes', 'lifehabits', 'people', 'career', 'learn', 'play', 'settings', 'patchnotes']) {
      actions.go(v); const b = pcBar(); if (!b) { if (!['garage', 'transactions'].includes(v)) bad.push(v + ': none'); continue; } if (getComputedStyle(b).position !== 'sticky') bad.push(v); n.push(v); }
    return [!bad.length && n.length > 18, {bad}]; })()""",
  # A link to a list of recipes is caught before anything is sent; one recipe's link isn't.
  "Recipe links: a list page isn't treated as a recipe": """(() => {
    const u = 'https://www.allrecipes.com/recipes/16793/main-dish/quiche/'; lpRecipeFromLink(u); const err = lplLinkState && lplLinkState.err; lplLinkState = null;
    return [err === 'list' && !LP_LIST.test('https://www.allrecipes.com/recipe/10222/raspberry-and-almond-shortbread-thumbprints/'), err]; })()""",
  # Sync: a blank copy on the relay must not replace data here, and a blank device must take the relay's data back, not send its own blank.
  "Sync: a blank device never erases another device's data": """(async () => {
    const f = window.fetch, full = JSON.parse(JSON.stringify(S)); delete full.demo; full.modifiedAt = 1000; let sent = 0, box;
    Object.assign(SY, await syncDerive('ABCD-EFGH-JKMN-PQRS'), {on: true, reset: false, relay: 'https://relay.test', ver: 1, pushedMod: 1000});
    window.fetch = async (u, o) => o && o.method === 'PUT' ? (sent++, new Response('{"ver":3}', {status: 200})) : new Response(box, {status: 200, headers: {'x-ver': '2'}});
    try {
      S = migrate(JSON.parse(JSON.stringify(full))); const n = S.bills.length; box = await syncLock({...freshData(), modifiedAt: 9e12}); const a = await syncPull({silent: true}), kept = S.bills.length === n, back = await syncPush();
      S = freshData(); H = {checking: {rows: []}, savings: {rows: []}}; const none = await syncPush(), s1 = sent; box = await syncLock(full); const b = await syncPull({silent: true});
      return [n > 0 && a === 'ours-newer' && kept && back === 'sent' && none === 'same' && s1 === 1 && b === 'applied' && S.bills.length === n && !needsSetup(), {n, a, kept, back, none, s1, b, got: S.bills.length}];
    } finally { window.fetch = f; SY.on = false; } })()""",
  # Cut for the public release: never live, even with an old "on" switch saved in the file, and gone from the sidebar.
  "Cut features stay off, even with old switches saved": """(() => {
    const L = LB(); ['tax', 'paid', 'stub', 'shift', 'lean'].forEach(k => L.on[k] = true); LPL().on.fast = true; LPL().on.household = true; LP().labs = {on: {household: true}};
    const money = ['tax', 'paid', 'stub', 'shift', 'lean'].filter(k => labLive(k)), life = ['fast', 'household'].filter(k => lplOn(k) || lpLab(k));
    view = 'lifehabits'; render(); const fasting = /Fasting/.test(document.querySelector('#view').innerText);
    view = 'labs'; render(); const labsGone = view === 'dashboard', side = document.querySelector('#sidenav').innerText;
    return [!money.length && !life.length && !fasting && labsGone && !document.querySelector('#sidenav [data-id="labs"]') && !hhLive(), {money, life, fasting, labsGone, side: side.replace(/\\n/g, ' | ')}]; })()""",
  "Turning a Money Labs tool off keeps its data": """(() => {
    const L = LB(); L.on.back = true; L.back = L.back || {}; const before = JSON.stringify(L.back); L.on.back = false; save(); const after = JSON.stringify(LB().back);
    return [before === after, {before: before.slice(0, 60)}]; })()""",

  # ---------------- Life Labs ----------------
  "Faster logging: copy yesterday copies every item and its calories": """(() => {
    const d = LP(), y = addDays(todayISO(), -1), t = todayISO(); d.log[y] = [{id: 'a', name: 'Eggs', cal: 140, p: 12, qty: 2, meal: 'breakfast'}, {id: 'b', name: 'Toast', cal: 80, p: 3, qty: 1, meal: 'breakfast'}]; d.log[t] = [];
    const add = lplCopy(y, t, ''); const cal = lpTotals(t).cal; return [add.length === 2 && cal === 360 && d.log[t][0].id !== 'a', {n: add.length, cal}]; })()""",
  # 21 days at 2,000 a day while the trend falls 0.5 lb a week (1/14 lb a day):
  # burn = 2,000 + (0.5/7) x 3,500 = 2,250. Goal lose 1 lb a week: 2,250 - 500 = 1,750 (above the 1,500 floor).
  "A target that learns: 2,000 a day and -0.5 lb a week means a 2,250 burn": """(() => {
    const d = LP(), td = todayISO(); Object.assign(d.me, {sex: 'm', age: 40, heightIn: 70, weight: 200, act: '1.375', goal: 'lose1'}); d.log = {}; d.weights = [];
    for (let i = 21; i >= 1; i--) { const day = addDays(td, -i); d.log[day] = [{id: 'x' + i, name: 'Day', cal: 2000, p: 100, qty: 1, meal: 'lunch'}]; }
    for (let i = 21; i >= 0; i -= 3) d.weights.push({date: addDays(td, -i), lb: Math.round((200 - (21 - i) * 0.5 / 7) * 100) / 100});
    const a = lplAdapt(); return [a.ready && a.burn === 2250 && a.sug === 1750, {burn: a.burn, sug: a.sug, logged: a.logged}]; })()""",
  # UPC-A 036000291452: odd places 0+6+0+2+1+5 = 14, x3 = 42; even places 3+0+0+9+4 = 16; 58 -> check digit 2.
  "Barcode scanning: check digits and UPC/EAN as the same product": """(() => {
    const ok = lpCodeOk('036000291452'), bad = lpCodeOk('036000291453'), same = lpCodeKey('0036000291452') === lpCodeKey('036000291452');
    return [ok && !bad && same, {ok, bad, same}]; })()""",
  # UPC-E 0425261 + check 4 expands to UPC-A 042100005264 (0 42 1 0000 526 4). Read as EAN-8 its check would be 0, so
  # before Life 1.5 every such code was rejected. Then: draw a small UPC-E and a small sideways UPC-A, and read them back.
  "Barcode scanning: small UPC-E codes and sideways codes read": """(async () => {
    const norm = [lpCodeNorm('04252614'), lpCodeNorm('0042100005264', 'UPCE'), lpCodeNorm('96385074'), lpCodeNorm('04252615')];
    const L = {0:'0001101',1:'0011001',2:'0010011',3:'0111101',4:'0100011',5:'0110001',6:'0101111',7:'0111011',8:'0110111',9:'0001011'}, G = {}, R = {};
    for (const k in L) { R[k] = L[k].replace(/./g, b => b === '0' ? '1' : '0'); G[k] = R[k].split('').reverse().join(''); }
    const upce = '101' + 'EOEEOO'.split('').map((p, i) => (p === 'E' ? G : L)['425261'[i]]).join('') + '010101';
    const upca = c => '101' + c.slice(0, 6).split('').map(d => L[d]).join('') + '01010' + c.slice(6).split('').map(d => R[d]).join('') + '101';
    const frame = (bits, mod, turn) => { const c = document.createElement('canvas'); c.width = 1920; c.height = 1080; const x = c.getContext('2d');
      x.fillStyle = '#777'; x.fillRect(0, 0, 1920, 1080); const w = (bits.length + 18) * mod, h = 60 * mod; x.save(); x.translate(960, 540); if (turn) x.rotate(Math.PI / 2);
      x.fillStyle = '#fff'; x.fillRect(-w / 2, -h / 2 - 10, w, h + 20); x.fillStyle = '#000'; [...bits].forEach((b, i) => { if (b === '1') x.fillRect(-w / 2 + (9 + i) * mod, -h / 2, mod, h); }); x.restore(); return c; };
    const zx = await lpZxReady(); if (!zx) return [false, 'the WebAssembly reader did not load'];
    const read = async c => { for (const crops of [[[.6, .45, 1400]], [[1, 1, 1920]], [[.32, .26, 0, 2.2]]]) { const r = await lpScanRead(c, 1920, 1080, null, crops, zx); if (r) return r; } return ''; };
    const a = await read(frame(upce, 2, false)), b = await read(frame(upca('036000291452'), 2, true));
    const ok = norm[0] === '042100005264' && norm[1] === '042100005264' && norm[2] === '96385074' && norm[3] === '' && a === '042100005264' && b === '036000291452';
    return [ok, {norm, upce: a, sideways: b}]; })()""",
  "Food and money: groceries and eating out add up": """(() => {
    const cat = n => (S.categories.find(c => c.name === n) || {}).id;
    const g = cat('Groceries'), o = cat('Dining Out'); if (!g || !o) return [false, 'sample data lacks Groceries or Dining Out'];
    S.transactions.push({id: 'q1', type: 'expense', amount: 100, date: '2030-01-05', catId: g}, {id: 'q2', type: 'expense', amount: 50, date: '2030-01-06', catId: g}, {id: 'q3', type: 'expense', amount: 30, date: '2030-01-07', catId: o});
    const r = lplSpend('2030-01-01', '2030-01-31'); return [r.g === 150 && r.o === 30 && r.gn === 2 && r.on === 1, r]; })()""",
  "Recipes count their calories: reads amounts and units": """(() => {
    const a = lplIng('1 ½ cups cooked white rice'), b = lplIng('2 lb boneless chicken breast'), c = lplIng('3 cloves garlic, minced'), e = lplIng('1/2 tsp salt');
    const ok = a.qty === 1.5 && a.unit === 'cup' && Math.abs(b.qty * b.per - 907.2) < .1 && b.name === 'chicken breast' && c.qty === 3 && c.unit === 'each' && c.name === 'garlic' && Math.abs(e.qty - .5) < 1e-9 && e.unit === 'cup';
    return [ok, {a, b: [b.qty, b.per, b.name], c: [c.qty, c.unit, c.name], e: [e.qty, e.unit]}]; })()""",
  # Whole recipes, as bought (raw meat, dry pasta), against USDA totals worked by hand:
  # chicken & rice 454 g raw breast 545 + 2 cups cooked rice 411 + 1 cup broccoli 31 + 2 tbsp oil 239 = 1,226;
  # spaghetti 1 lb dry 1,684 + 1 lb 80/20 beef 1,153 + 24 oz jar marinara 340 + 1/2 cup parmesan 216 = 3,393;
  # pancakes 1.5 cups flour 683 + 2 tbsp sugar 97 + 1.25 cups 2% milk 153 + 1 egg 72 + 3 tbsp butter 305 = 1,310.
  # And lookalikes: rice vinegar isn't rice, almond milk isn't dairy milk, chicken broth isn't chicken, salt isn't a granola bar.
  "Recipes count their calories: whole recipes within 2% of hand math": """(async () => {
    await lpUsdaLoad(); const total = ing => lplSum(lplRcalRows({id: 'qa' + Math.random(), ing: ing.join('\\n')}).filter(x => x.u).map(x => x.cal));
    const got = {rice: total(['1 lb boneless skinless chicken breast', '2 cups cooked white rice', '1 cup broccoli florets', '2 tbsp olive oil', '1 tsp salt']),
      spag: total(['1 lb spaghetti', '1 lb ground beef', '1 jar marinara sauce', '1/2 cup grated parmesan']),
      cakes: total(['1 1/2 cups all-purpose flour', '2 tbsp sugar', '1 1/4 cups milk', '1 egg', '3 tbsp butter, melted'])};
    const want = {rice: 1226, spag: 3393, cakes: 1310}, off = Object.keys(want).filter(k => Math.abs(got[k] - want[k]) / want[k] > .02);
    const name = l => { const p = lplIng(l), u = lplRawFind(p); return u ? u.key : 'usda'; };
    const look = {v: name('2 tbsp rice vinegar'), m: name('1 cup almond milk'), b: name('2 cups chicken broth'), s: name('1 tsp salt')};
    const lookOk = look.v === 'vinegar' && look.m === 'plantmilk' && look.b === 'chbroth' && look.s === 'salt';
    return [!off.length && lookOk, {got, want, look}]; })()""",
  "Recipes from a link or text: finds the link, and sorts pasted text": """(() => {
    const L1 = lpLinkOf('https://www.allrecipes.com/recipe/123/tacos/'), L2 = lpLinkOf('Check this out https://site.com/r/1'), L3 = lpLinkOf('Taco Tuesday\\nServes 4');
    const p = lplParse('Taco Tuesday\\nServes 4\\nIngredients\\n1 lb ground turkey\\n8 taco shells\\n1 cup cheese\\nDirections\\nBrown the turkey.\\nFill the shells.');
    const ok = L1 && L2 === 'https://site.com/r/1' && !L3 && p.name === 'Taco Tuesday' && p.servings === 4 && p.ing.split('\\n').length === 3 && p.steps.split('\\n').length === 2;
    return [ok, {L1, L2, L3, p}]; })()""",
  # Save from Safari: runs the Shortcut's own script on a made-up recipe page, then pastes what it copied. 1,300 cal -> 1300; PT1H30M -> 1 hr 30 min.
  "Save from Safari: the Shortcut's script and the paste box save a full recipe": """(async () => {
    const page = document.createElement('script'); page.type = 'application/ld+json';
    page.textContent = JSON.stringify([{'@type': ['Recipe', 'NewsArticle'], name: 'Test &amp; Cookies <b>x</b>', recipeYield: ['36', '36 cookies'], totalTime: 'PT1H30M', recipeCategory: ['Dessert'], recipeIngredient: ['1 cup butter', '2 cups flour'],
      recipeInstructions: [{'@type': 'HowToStep', text: 'Mix it.', image: 'zz'}, {'@type': 'HowToSection', name: 'Bake', itemListElement: [{'@type': 'HowToStep', text: 'Bake it.'}]}], nutrition: {calories: '1,300 kcal', proteinContent: '2 g', fatContent: '5 g', carbohydrateContent: '18 g'}, review: [{reviewBody: 'SECRET'}]}]);
    document.head.appendChild(page); let got = ''; const run = new Function('completion', 'location', LP_SHARE_JS); run(x => { got = x; }, {href: 'https://www.allrecipes.com/recipe/1/test/#top'}); page.remove();
    let none = ''; run(x => { none = x; }, {href: 'https://a.com/x'});
    const n0 = LP().recipes.length; lplPaste = got; const took = lpRecipeFromShare(), r = LP().recipes[LP().recipes.length - 1];
    lplPaste = got; lpRecipeFromShare(); const n1 = LP().recipes.length; lplPaste = none; lpRecipeFromShare(); const miss = lplLinkState.err;
    const bad = lpSharedOf('Vestige recipe: {"url":"javascript:alert(1)","recipe":{"@type":"Recipe","name":"x","recipeIngredient":["a"]}}');
    const ok = took && n1 === n0 + 1 && r.name === 'Test & Cookies x' && r.servings === 36 && r.time === '1 hr 30 min' && r.cal === 1300 && r.p === 2 && r.c === 18 && r.f === 5 && r.ing === '1 cup butter\\n2 cups flour' && r.steps === 'Mix it.\\nBake:\\nBake it.'
      && r.src === 'https://www.allrecipes.com/recipe/1/test/' && r.site === 'allrecipes.com' && r.siteCat === 'Dessert' && !/SECRET|zz/.test(got) && !lpLinkOf(got) && miss === 'noshare' && bad && !bad.j;
    return [ok, {got, r, n0, n1, miss, bad}]; })()""",
  "Grocery aisles: common items land in the right aisle": """(() => {
    const want = {'frozen peas': 'frozen', 'paper towels': 'home', 'chicken broth': 'pantry', 'peanut butter': 'pantry', 'ground beef': 'meat', 'eggs': 'dairy', 'cream cheese': 'dairy', 'tortillas': 'bakery',
      'bananas': 'produce', 'bell pepper': 'produce', 'orange juice': 'drinks', 'garlic powder': 'pantry', 'black pepper': 'pantry', 'ice cream': 'frozen', 'tomato sauce': 'pantry', 'coffee': 'drinks'};
    const bad = Object.entries(want).filter(([k, v]) => lplAisle(k) !== v).map(([k, v]) => `${k}: ${lplAisle(k)} (want ${v})`); return [!bad.length, bad]; })()""",
  # Daily habit done on 0,1,2 days ago, rested 3 days ago, done 4 and 5, missed 6.
  # Kinder habits (always on since 1.4): the rest day doesn't break it, so the streak is 5, not 3.
  "Kinder habits: a rest day keeps the streak": """(() => {
    const d = LP(), td = todayISO(), h = {id: 'kh', name: 'Walk', days: [], created: addDays(td, -30)}; d.habits = [h]; d.done = {}; LPL().skip = {};
    [0, 1, 2, 4, 5].forEach(i => { d.done[addDays(td, -i)] = ['kh']; }); LPL().skip[addDays(td, -3)] = ['kh'];
    const on = lpStreak(h); return [on === 5, {on}]; })()""",
  # "Gym 3 times a week", nothing done yet: Monday has 7 days left, so no nudge; Friday has 3 left, so nudge; Sunday nudges.
  # After 3 sessions it never nudges. A rest day never nudges.
  "Kinder habits: reminders only nudge when the week runs out of days": """(() => {
    const d = LP(), td = todayISO(), mon = lplWeekStart(addDays(td, 7)), fri = addDays(mon, 4), sun = addDays(mon, 6), h = {id: 'g3', name: 'Gym', days: [], perWeek: 3, created: addDays(td, -30)};
    d.habits = [h]; d.done = {}; LPL().skip = {}; LPL().on.kind = true;
    const a = lpNeeds(h, mon), b = lpNeeds(h, fri), c = lpNeeds(h, sun); [mon, addDays(mon, 1), addDays(mon, 2)].forEach(x => { d.done[x] = ['g3']; }); const done3 = lpNeeds(h, sun);
    const daily = {id: 'dr', name: 'Read', days: [], created: addDays(td, -30)}; LPL().skip[sun] = ['dr']; const rest = lpNeeds(daily, sun);
    return [!a && b && c && !done3 && !rest, {mon: a, fri: b, sun: c, after3: done3, rested: rest}]; })()""",
  "Weekly check-in: averages the days you logged": """(() => {
    const d = LP(), td = todayISO(); d.log = {}; d.log[addDays(td, -2)] = [{id: 'w1', name: 'A', cal: 2000, qty: 1, meal: 'lunch'}]; d.log[addDays(td, -4)] = [{id: 'w2', name: 'B', cal: 1800, qty: 1, meal: 'lunch'}];
    const w = lplWeekData(); return [w.logged === 2 && Math.round(w.cal) === 1900, {logged: w.logged, cal: w.cal}]; })()""",

  # ---------------- Life Labs being tested (Dec 11): recipe costs from prices, life goals ----------------
  "Recipe costs starts off; Life goals is always on (graduated in Life 1.9)": """(() => {
    const off = !lplOn('icost'), goalsOn = lplOn('goals'); view = 'liferecipes'; render(); const shown = /Cost a serving/.test(document.querySelector('#view').innerText);
    view = 'lifehabits'; render(); const goals = /Your goals/.test(document.querySelector('#view').innerText); return [off && goalsOn && !shown && goals, {off, goalsOn, shown, goals}]; })()""",
  # Sheet pan chicken (4 servings): 1.5 lb chicken at $3.99/lb = 5.985; 2 cups broccoli = 2 x 91 g = 182 g of a 12 oz (340.2 g)
  # bag at $2.49 = 1.332; 2 sweet potatoes = 2 x 130 g = 260 g at $1.29/lb (453.6 g) = 0.739; 2 tbsp oil = 29.6 ml of
  # 16.9 fl oz (499.7 ml) at $8.99 = 0.532. Total 8.59, a serving 2.15.
  "Recipe costs: a recipe's cost a serving from ingredient prices matches hand math": """(() => {
    LPL().on.icost = true; const r = LP().recipes.find(x => /Sheet pan/.test(x.name)), c = lpcRecipe(r);
    const ok = c.priced === 4 && Math.abs(c.total - 8.59) < 0.01 && Math.abs(c.serv - 2.15) < 0.01 && Math.abs(lplCostServ(r) - c.serv) < 1e-9;
    LPL().on.icost = false; const typed = lplCostServ(r) === r.cost / r.servings; return [ok && typed, {total: c.total, serv: c.serv, typed}]; })()""",
  # Grocery: "2 lb chicken breast" at $3.99/lb = 7.98; "Shredded cheese" has no amount, so one 8 oz bag = 3.49.
  "Recipe costs: grocery items cost the amount listed, or one package": """(() => {
    LPL().on.icost = true; const a = lpcGroc({text: '2 lb chicken breast'}), b = lpcGroc({text: 'Shredded cheese'}), c = lpcGroc({text: 'Paper towels'});
    return [Math.abs(a - 7.98) < 0.001 && b === 3.49 && c === null, {a, b, c}]; })()""",
  # Lose from 192 to 175 by 5s: milestones 190, 185, 180, then 175. A weigh-in at 183 reaches 190 and 185, and is 9/17 = 53% there.
  "Life goals: weight milestones tick off from weigh-ins": """(() => {
    LPL().on.goals = true; const td = todayISO(), d = LP(); d.weights = [{date: addDays(td, -20), lb: 192}, {date: td, lb: 183}];
    const g = {id: 'g1', kind: 'weight', name: 'Get to 175', start: 192, target: 175, made: addDays(td, -20), ms: [190, 185, 180, 175].map(v => ({id: 'm' + v, at: v}))}; LPL().goals = [g];
    const s = lpgState(g), got = s.ms.filter(m => m.doneOn).map(m => m.at); return [got.join() === '190,185' && s.pct === 53 && s.left === 8, {got, pct: s.pct, left: s.left}]; })()""",

  # Money habits: "No eating out" started 5 days ago; dining on 2 of those days (and none on the others) leaves exactly those 2 unchecked.
  # Habits that save money: 3 checked days x $12 = $36 this month (when all 3 fall in this month).
  "Money habits check themselves from transactions, and saved money adds up": """(() => {
    LPL().on.autohabit = true; LPL().on.habitsave = true; const td = todayISO(), dine = S.categories.find(c => iconFor(c.name) === 'dining');
    S.transactions = S.transactions.filter(t => !(lpmKinds()[t.catId] === 'o' || lpmKinds()[t.catId] === 'c'));
    [2, 4].forEach(i => S.transactions.push({id: 'tq' + i, date: addDays(td, -i), amount: 9, type: 'expense', catId: dine.id, desc: 'Lunch'}));
    const h = {id: 'hq', name: 'No eating out', days: [], created: addDays(td, -5), auto: 'noout', saves: 12}; LP().habits.push(h); LP().done = {}; lpmSync();
    const done = [1, 2, 3, 4, 5].map(i => lpDid(h, addDays(td, -i))), want = [true, false, true, false, true];
    const inMonth = [1, 3, 5].filter(i => addDays(td, -i).slice(0, 7) === td.slice(0, 7)).length, saved = lpmSaved(h, td.slice(0, 7) + '-01', td);
    return [done.join() === want.join() && saved === inMonth * 12, {done, saved, inMonth}]; })()""",
  # ---------------- Life Labs being tested (Dec 12): goals with a money side, cook from the pantry, grocery price history ----------------
  "The three Dec 12 ideas start off, even with sample data": """(() => {
    const off = ['goalmoney', 'pantrycook', 'pricehist'].filter(k => lplOn(k)); view = 'liferecipes'; render(); const strip = /Cook from your pantry/.test(document.querySelector('#view').innerText);
    view = 'lifegoals'; render(); const money = /The money side/.test(document.querySelector('#view').innerText); return [!off.length && !strip && !money, {off, strip, money}]; })()""",
  # A new goal "Beach trip" with a new $150 savings goal. "No takeout" saves $5 and is checked today and yesterday = $10
  # (on the 1st, only today is in this month = $5). $4 already added this month, so Move offers the rest: 10 - 4 = $6.
  "Goals with a money side: new savings goal, habit savings, and Move adds the difference": """(() => {
    LPL().on.goalmoney = true; const td = todayISO(), ym = td.slice(0, 7), h = {id: 'hm', name: 'No takeout', days: [], created: ym + '-01', saves: 5}; LP().habits.push(h); LP().done = {};
    const days = [0, 1].map(i => addDays(td, -i)).filter(d => d.startsWith(ym)), want = days.length * 5; days.forEach(d => (LP().done[d] = LP().done[d] || []).push('hm'));
    actions.lpgEdit('new:other'); const f = document.querySelector('#mform'); f.elements.name.value = 'Beach trip'; f.elements.h_hm.checked = true; f.elements.lpgm_gid.value = 'new'; f.elements.lpgm_gid.onchange(); f.elements.lpgm_amt.value = '150';
    f.requestSubmit(); const g = lpgList().find(x => x.name === 'Beach trip'), sg = g && S.goals.find(x => x.id === (g.money || {}).gid);
    sg.current = 4; sg.log = [{date: td, amount: 4}]; const st = lpgmState(g);
    actions.lpgmMove(g.id); const amt = document.querySelector('#mform').elements.amount.value; document.querySelector('#mform').requestSubmit();
    return [sg && sg.target === 150 && st.byHabits === want && st.toMove === want - 4 && amt === (want - 4).toFixed(2) && sg.current === want && st.pct === 3, {target: sg && sg.target, by: st.byHabits, move: st.toMove, amt, cur: sg.current, pct: st.pct}]; })()""",
  # Pantry has olive oil, chicken breast and broccoli. Sheet pan chicken misses only "2 sweet potatoes" (260 g at $1.29/lb = 0.74).
  # A two-line recipe of chicken breast and "salt to taste" is ready (salt to taste doesn't count). Ready ones come first.
  "Cook from the pantry: ready first, missing items and their cost, 'to taste' skipped": """(() => {
    LPL().on.pantrycook = true; LPL().on.icost = true; LPL().pantry = ['Olive oil', 'Chicken breast', 'Broccoli'];
    LP().recipes.push({id: 'rq', name: 'Plain chicken', servings: 2, ing: '1 lb chicken breast\\nSalt and pepper to taste'});
    const L = lppList(), names = L.map(x => x.r.name), sp = L.find(x => /Sheet pan/.test(x.r.name));
    const ok = names[0] === 'Plain chicken' && L[0].grp === 0 && sp.grp === 1 && sp.miss.length === 1 && /sweet potato/.test(sp.miss[0]) && Math.abs(sp.buy - 0.74) < 0.01 && Math.abs(L[0].serv - 1.995) < 0.001;
    actions.lppTonight('rq'); return [ok && LP().week[todayISO()].recipeId === 'rq', {names, buy: sp && sp.buy, serv: L[0].serv}]; })()""",
  # $4.00 for 1 lb 120 days ago, now $9.00 for a 2 lb pack: compared at 2 lb, $8.00 -> $9.00 = +12.5%, Going up.
  # Changing it to $9.50 keeps $9.00 (dated 10 days ago) in the history.
  "Grocery price history: compares per pound, and keeps the old price when one changes": """(() => {
    LPL().on.pricehist = true; const td = todayISO(), x = {id: 'pq', name: 'Ground pork', price: 9, amt: 2, unit: 'lb', at: addDays(td, -10), hist: [{at: addDays(td, -120), price: 4, amt: 1, unit: 'lb'}]}; lpcPrices().push(x);
    const t = lphTrend(x), a = Math.abs(t.pct - 12.5) < 1e-9 && t.label[0] === 'Going up' && t.base.eq === 8;
    actions.lpcEdit('pq'); const f = document.querySelector('#mform'); f.elements.price.value = '9.50'; f.requestSubmit();
    const h = x.hist.map(e => e.price).join(), M = lphMonths(), last = M.rows[M.rows.length - 1], spent = lplSpend(td.slice(0, 7) + '-01', td).g;
    return [a && h === '4,9' && x.price === 9.5 && last.spent === spent, {pct: t.pct, h, spent: last.spent}]; })()""",
  # ---------------- Security (Dec 11): a tampered backup file can't add markup to any page ----------------
  "A tampered backup can't inject markup (ids, numbers, colors, Life data)": """(async () => {
    const bad = 'x"><img src=x id=pwn onerror=1>';
    const d = await buildPackage(); d.categories.push({id: bad, name: 'Bad <b>cat</b>', budget: 5}); d.nsGoal = bad;
    d.pay = {freq: 'biweekly', anchor: bad, amount: 100, d2: bad}; d.shifts = {rate: bad, otMult: bad};
    d.lp = d.lp || {}; d.lp.weights = [{date: todayISO(), lb: bad}]; d.lp.habits = [{id: bad, name: 'Walk', days: []}]; d.lp.labs = Object.assign({}, d.lp.labs || {}, {on: {pricehist: true}, prices: [{id: 'p1', name: 'Rice', price: 2, amt: 1, unit: 'lb', at: todayISO(), hist: [{at: addDays(todayISO(), -9), price: bad, amt: bad, unit: bad}, {at: bad, price: 1}]}]});
    const stash = PREVIEW; let applied = true; try { await applyPackage(d); } catch(e) { applied = false; }
    const pages = ['dashboard', 'transactions', 'budget', 'bills', 'goals', 'networth', 'reports', 'settings', 'lifetoday', 'lifefood', 'lifehabits', 'liferecipes'];
    const hits = []; for (const v of pages) { view = v; try { render(); } catch(e) {} if (document.getElementById('pwn')) hits.push(v); }
    try { lplOpenSet = new Set(['pricehist']); lphOpen.add('p1'); view = 'lifelabs'; render(); } catch(e) {} if (document.getElementById('pwn')) hits.push('price history');
    try { actions.paySetup(); } catch(e) {} if (document.getElementById('pwn')) hits.push('pay modal');
    try { actions.nsSetup && actions.nsSetup(); } catch(e) {} if (document.getElementById('pwn')) hits.push('no-spend modal');
    return [!hits.length, {applied, hits}]; })()""",

  # ---------------- Life basics the Labs tools lean on ----------------
  # Navy, male, height 70, neck 16.5, waist 40: 86.010 log10(23.5) - 70.041 log10(70) + 36.76 = 25.45%.
  "Your body: Navy body fat and BMI": """(() => {
    const d = LP(); Object.assign(d.me, {sex: 'm', age: 35, heightIn: 70}); d.weights = [{date: todayISO(), lb: 215.2}]; d.meas = [{date: todayISO(), neck: 16.5, waist: 40}];
    const B = lpBody(true); return [B.bf === 25.5 && B.bmi === 30.9, {bf: B.bf, bmi: B.bmi, lean: B.lean}]; })()""",
  "Daily target never goes below the safe minimum": """(() => {
    const d = LP(); d.weights = []; Object.assign(d.me, {sex: 'f', age: 70, heightIn: 58, weight: 95, act: '1.2', goal: 'lose1', calOverride: ''}); d.meas = [];
    const t = lpTargets(); return [t && t.cal >= 1200, t && t.cal]; })()""",
}

async def main():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url, failed = f"http://127.0.0.1:{PORT}/", 0
    async with async_playwright() as p:
        kw = {"args": ["--no-sandbox"]}
        if os.environ.get("CHROME"): kw["executable_path"] = os.environ["CHROME"]
        browser = await p.chromium.launch(**kw)

        async def fresh(w=1400, h=900):
            pg = await browser.new_page(viewport={"width": w, "height": h}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto(url); await pg.wait_for_function("typeof actions === 'object' && typeof render === 'function'")
            await pg.evaluate("actions.loadDemo()"); await pg.evaluate("lpUsdaLoad()"); await pg.wait_for_timeout(600)
            return pg, errs

        print("Save from Safari and the recipe reader clean recipes the same way")
        app, relay = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read(), open(os.path.join(ROOT, "..", "relay", "worker.js"), encoding="utf-8").read()
        copy = app.split("/* same as relay/worker.js: start */")[1].split("/* same as relay/worker.js: end */")[0].strip()
        good = copy in relay; failed += 0 if good else 1
        print(f"  {'pass' if good else 'FAIL'}  the app's copy matches relay/worker.js")
        print("Math and behavior")
        for name, js in CHECKS.items():
            pg, errs = await fresh()
            try: ok, detail = await pg.evaluate(js)
            except Exception as e: ok, detail = False, f"error: {e}"
            if errs: ok, detail = False, {"script errors": errs[:3], "detail": detail}
            failed += 0 if ok else 1
            print(f"  {'pass' if ok else 'FAIL'}  {name}" + ("" if ok else f"\n        {json.dumps(detail, default=str)[:400]}"))
            await pg.close()

        print("Home draws on a fresh open")
        pg, errs = await fresh(390, 844)
        await pg.evaluate("S.setupDone = true; view = 'dashboard'; save();"); await pg.wait_for_timeout(500)
        await pg.reload(); await pg.wait_for_timeout(1500)
        t = await pg.evaluate("document.querySelector('#view').innerText")
        good = len(t) > 150 and "couldn't load" not in t and not errs; failed += 0 if good else 1
        print(f"  {'pass' if good else 'FAIL'}  Home loads after closing and reopening"); await pg.close()
        print("Every Labs tool and its new home opens without errors")
        homes = ["dashboard", "reports", "bills", "goals", "budget", "lifetoday", "lifefood", "lifehabits", "lifeimport", "lifecalc", "lifecosts", "lifepantry", "lifesaved", "lifeburn", "lifekind", "lifeweek", "liferecipes", "lifelabs", "lifegoals"]
        for w, h, label in [(1400, 900, "computer"), (390, 844, "phone")]:
            for pay in ["hourly", "salary"]:
                pg, errs = await fresh(w, h)
                await pg.evaluate(f"S.payType = '{pay}'; if ('{pay}' === 'hourly') S.shifts = Object.assign({{}}, S.shifts || {{}}, {{rate: 20}}); save();")
                bad = []
                for v in homes:
                    errs.clear(); n = await pg.evaluate(f"(() => {{ view = '{v}'; render(); return document.querySelector('#view').innerText.length; }})()")
                    if n < 150 or errs: bad.append(f"{v}: {errs[:2] or 'nearly empty'}")
                money = await pg.evaluate("LAB_GROUPS.flatMap(g => g[1])"); life = await pg.evaluate("LPL_GROUPS.flatMap(g => g[1])")
                for k in money:
                    errs.clear(); await pg.evaluate(f"(() => {{ const L = LB(); L.on['{k}'] = true; labOpenSet = new Set(['{k}']); view = 'labs'; render(); }})()")
                    if errs: bad.append(f"Labs {k}: {errs[:2]}")
                for k in life:
                    errs.clear(); await pg.evaluate(f"(() => {{ LPL().on['{k}'] = true; lplOpenSet = new Set(['{k}']); view = 'lifelabs'; render(); }})()")
                    if errs: bad.append(f"Life Labs {k}: {errs[:2]}")
                failed += len(bad)
                print(f"  {'pass' if not bad else 'FAIL'}  {label}, {pay}: {len(homes)} pages" + ("" if not bad else "\n        " + "\n        ".join(bad)))
                await pg.close()
        await browser.close()
    srv.shutdown()
    print(f"\n{'All Labs checks passed.' if not failed else f'{failed} check(s) failed.'}")
    sys.exit(1 if failed else 0)

asyncio.run(main())
