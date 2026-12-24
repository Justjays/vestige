#!/usr/bin/env python3
"""Sync checks: two real copies of the app, kept in step through the real relay code (run on this computer).

Each check takes both devices offline, changes something on each, brings them back, and makes sure nothing is lost,
doubled or brought back from the dead. Ends with a random run of hundreds of edits that must finish with both devices alike.

  python3 tools/qa/sync_test.py                                 # exits 1 if anything fails
  CHROME=/usr/bin/google-chrome python3 tools/qa/sync_test.py   # use an installed Chrome instead
"""
import asyncio, functools, http.server, os, subprocess, sys, threading
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); SITE, PORT, RELAY = os.path.join(HERE, "..", "..", "site"), 8811, 8812

HELP = """
window.T = {off: false, day: todayISO(),
  tx(id, amount, x = {}){ S.transactions.push({id, date: T.day, type: "expense", amount, desc: id, catId: "c1", acct: "checking", created: 1, ...x}); persist(); },
  del(k, id){ S[k] = S[k].filter(x => x.id !== id); persist(); },
  ed(k, id, x){ Object.assign(S[k].find(v => v.id === id), x); persist(); },
  at(k, id){ return S[k].find(v => v.id === id); }, n(k, id){ return S[k].filter(v => v.id === id).length; },
  life(f){ f(LP()); persist(); },
  async sync(){ clearTimeout(_syTimer); while (_syBusy) await new Promise(r => setTimeout(r, 10)); await syncNow("test"); while (_syBusy) await new Promise(r => setTimeout(r, 10)); clearTimeout(_syTimer); return SY.status; },
  all(){ const o = JSON.parse(JSON.stringify(S)); delete o.modifiedAt; if (o.labs) delete o.labs.health;
    const trim = v => { if (Array.isArray(v)) return v.map(trim); if (!v || typeof v !== "object") return v; for (const k in v) { v[k] = trim(v[k]); if (v[k] && typeof v[k] === "object" && !Object.keys(v[k]).length) delete v[k]; } return v; }; return trim(o); }};
{ const f = window.fetch; window.fetch = (u, o) => T.off && String(u).includes(":%d") ? Promise.reject(new TypeError("Failed to fetch")) : f(u, o); }
""" % RELAY
SEED = """(() => { S = migrate({seenVer: APP_VERSION, setupDone: true, billBal: false, categories: [{id: "c1", name: "Food", budget: 100}, {id: "c2", name: "Fun", budget: 50}],
  transactions: [{id: "t1", date: T.day, type: "expense", amount: 10, desc: "one", catId: "c1", acct: "checking", created: 1}, {id: "t2", date: T.day, type: "expense", amount: 20, desc: "two", catId: "c1", acct: "checking", created: 1}],
  bills: [{id: "b1", name: "Power", amount: 80, dueDay: 5, catId: "c1", freq: "monthly", paid: {}}, {id: "b2", name: "Water", amount: 40, dueDay: 9, catId: "c1", freq: "monthly", paid: {}}],
  goals: [{id: "g1", type: "save", name: "Trip", target: 1000, current: 100, log: [{date: "2026-01-01", amount: 100}]}], acctBal: {checking: {amount: 500, at: 1000}}}); save(); })()"""
# name, change on A, change on B, must be true on both afterwards
CASES = [
  ("each adds a purchase", "T.tx('a1', 5)", "T.tx('b1x', 6)", "T.n('transactions','a1')===1 && T.n('transactions','b1x')===1 && S.transactions.length===4"),
  ("different fields of the same purchase", "T.ed('transactions','t1',{amount:11})", "T.ed('transactions','t1',{desc:'renamed'})", "T.at('transactions','t1').amount===11 && T.at('transactions','t1').desc==='renamed'"),
  ("a deleted purchase stays deleted", "T.del('transactions','t2')", "T.tx('b2x', 7)", "T.n('transactions','t2')===0 && T.n('transactions','b2x')===1"),
  ("deleted on one, edited on the other: kept", "T.del('transactions','t2')", "T.ed('transactions','t2',{amount:21})", "T.n('transactions','t2')===1 && T.at('transactions','t2').amount===21"),
  ("same field on both: the later change wins", "T.ed('transactions','t1',{amount:12})", "T.ed('transactions','t1',{amount:13})", "T.at('transactions','t1').amount===13"),
  ("two bills marked paid", "S.bills[0].paid['2026-12']='m:2026-12-05'; persist()", "S.bills[1].paid['2026-12']='m:2026-12-09'; persist()", "!!T.at('bills','b1').paid['2026-12'] && !!T.at('bills','b2').paid['2026-12']"),
  ("a bill marked unpaid on one", "S.bills[0].amount=81; persist()", "S.bills[1].name='Water co'; persist()", "T.at('bills','b1').amount===81 && T.at('bills','b2').name==='Water co'"),
  ("both put money toward a goal", "S.goals[0].current=150; S.goals[0].log.push({date:T.day,amount:50}); persist()", "S.goals[0].current=130; S.goals[0].log.push({date:T.day,amount:30}); persist()", "S.goals[0].current===180 && S.goals[0].log.length===3"),
  ("balance: the newest check wins, with its time", "S.acctBal.checking={amount:450,at:2000}; persist()", "S.acctBal.checking={amount:470,at:1500}; persist()", "S.acctBal.checking.amount===450 && S.acctBal.checking.at===2000"),
  ("bills taken out of the same balance on both", "S.acctBal.checking.amount=420; S.bills[0].balAdj={'2026-12':{acct:'checking',amt:80,at:1000}}; persist()", "S.acctBal.checking.amount=460; S.bills[1].balAdj={'2026-12':{acct:'checking',amt:40,at:1000}}; persist()", "S.acctBal.checking.amount===380"),
  ("the same bill taken out on both counts once", "S.acctBal.checking.amount=420; S.bills[0].paid['2026-12']='m:2026-12-05'; S.bills[0].balAdj={'2026-12':{acct:'checking',amt:80,at:1000}}; persist()", "S.acctBal.checking.amount=420; S.bills[0].paid['2026-12']='m:2026-12-05'; S.bills[0].balAdj={'2026-12':{acct:'checking',amt:80,at:1000}}; persist()", "S.acctBal.checking.amount===420"),
  ("the same bank transaction on both comes in once", "T.tx('ba',9,{pid:'plaid1',src:'bank',review:true})", "T.tx('bb',9,{pid:'plaid1',src:'bank'}); S.bills[0].paid['2026-11']='bb'; persist()", "S.transactions.filter(t=>t.pid==='plaid1').length===1 && S.transactions.some(t=>t.id===S.bills[0].paid['2026-11'])"),
  ("the same payday logged on both counts once", "T.tx('pa',900,{type:'income',payday:T.day})", "T.tx('pb',900,{type:'income',payday:T.day})", "S.transactions.filter(t=>t.payday).length===1"),
  ("two equal purchases really made are both kept", "T.tx('s1',4,{desc:'Coffee'})", "T.tx('s2',4,{desc:'Coffee'})", "S.transactions.filter(t=>t.desc==='Coffee').length===2"),
  ("food, water, weight and journal", "T.life(d=>{d.log[T.day]=[{id:'fa',name:'Egg',cal:70,qty:1,meal:'breakfast'}]; d.water[T.day]=2; d.weights.push({date:T.day,lb:200}); d.journal={[T.day]:{mood:4}}})", "T.life(d=>{d.log[T.day]=[{id:'fb',name:'Rice',cal:200,qty:1,meal:'lunch'}]; d.water[T.day]=3; d.weights.push({date:T.day,lb:201}); d.journal={[T.day]:{note:'hi'}}})", "LP().log[T.day].length===2 && LP().water[T.day]===5 && LP().weights.length===1 && LP().journal[T.day].mood===4 && LP().journal[T.day].note==='hi'"),
  ("habits checked off on both", "T.life(d=>{d.done[T.day]=['h1','h2']})", "T.life(d=>{d.done[T.day]=['h2','h3']})", "LP().done[T.day].slice().sort().join()==='h1,h2,h3'"),
  ("a new category on one, its budget changed on the other", "S.categories.push({id:'c3',name:'Pets',budget:20}); persist()", "T.ed('categories','c1',{budget:140})", "S.categories.length===3 && T.at('categories','c1').budget===140"),
]
RAND = """(seed, tag) => { let s = seed; const r = n => (s = (s * 16807) %% 2147483647) %% n;
  for (let i = 0; i < 12; i++) { const L = S.transactions, x = L.length && L[r(L.length)]; const k = r(5);
    if (k < 2 || !x) { const id = tag + seed + "_" + i; T.tx(id, r(90) + 1); S.transactions.at(-1).catId = "c" + (1 + r(2)); (window.made = window.made || []).push(id); }
    else if (k === 2) { x.amount = r(500); } else if (k === 3) { x.note = tag + i; } else { S.transactions = L.filter(t => t !== x); (window.gone = window.gone || []).push(x.id); } }
  T.life(d => { d.water[T.day] = (d.water[T.day] || 0) + 1; }); persist(); }""".replace("%%", "%")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

async def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Quiet, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    relay = subprocess.Popen(["node", os.path.join(HERE, "relay_local.mjs"), str(RELAY)], stdout=subprocess.PIPE, text=True); assert relay.stdout.readline().strip() == "ready"
    bad = 0
    def say(ok, name, info=""):
        nonlocal bad; bad += not ok; print(f"  {'pass' if ok else 'FAIL'}  {name}{'' if ok else '  ' + str(info)[:700]}")
    try:
        async with async_playwright() as p:
            kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
            b = await p.chromium.launch(**kw)
            async def device():
                c = await b.new_context(service_workers="block"); g = await c.new_page(); g.errs = []; g.on("pageerror", lambda e: g.errs.append(str(e)))
                await g.goto(f"http://127.0.0.1:{PORT}/"); await g.wait_for_function("typeof actions==='object'&&typeof syncNow==='function'"); await g.evaluate(HELP); return g
            async def pair():
                A, B = await device(), await device(); await A.evaluate(SEED)
                await A.evaluate(f"SY.relay='http://127.0.0.1:{RELAY}'; actions.syncStart()")
                await B.evaluate("ph => actions.syncJoin({phrase: ph, relay: 'http://127.0.0.1:%d'})" % RELAY, await A.evaluate("SY.phrase")); return A, B
            async def settle(A, B):
                for g in (A, B, A, B): st = await g.evaluate("T.sync()"); assert st == "ok", (st, await g.evaluate("SY.err"))
            async def same(A, B): return await A.evaluate("([o]) => sySame(T.all(), o)", [await B.evaluate("T.all()")])
            for name, a, c, want in CASES:
                A, B = await pair(); await settle(A, B)
                for g in (A, B): await g.evaluate("T.off = true")
                await A.evaluate("() => {" + a + "}"); await asyncio.sleep(.02); await B.evaluate("() => {" + c + "}")
                for g in (A, B): await g.evaluate("T.off = false")
                try:
                    await settle(A, B); ok = [await g.evaluate(want) for g in (A, B)] + [await same(A, B), not A.errs + B.errs]
                except Exception as e: ok = [False, str(e)]
                say(all(x is True for x in ok), name, (ok, A.errs + B.errs, await A.evaluate("JSON.stringify([S.transactions,S.acctBal,S.goals,S.bills])")))
                await A.context.close(); await B.context.close()
            # the shared copy is gone from this browser: it comes back from the relay's older saves
            A, B = await pair(); await settle(A, B); await B.evaluate("SyBase.clear()"); await B.evaluate("T.off = true"); await B.evaluate("T.tx('late', 3)")
            for i in range(3): await A.evaluate(f"T.tx('m{i}', 1)"); await A.evaluate("T.sync()"); await asyncio.sleep(.01)
            await B.evaluate("T.off = false"); await settle(A, B)
            say(await same(A, B) and await A.evaluate("['late','m0','m1','m2'].every(i => T.n('transactions', i) === 1)"), "a browser that lost the shared copy still merges")
            # one device's clock is an hour behind: its changes still arrive
            await A.evaluate("{ const n = Date.now; Date.now = () => n() + 36e5; }"); await A.evaluate("T.tx('fast', 1)"); await settle(A, B)
            await B.evaluate("S.transactions.find(t => t.id === 'm0').amount = 77; rootSnapshot().modifiedAt += 1; SY.pushedMod = rootSnapshot().modifiedAt - 1; persistQuiet(); T.sync()"); await settle(A, B)
            say(await same(A, B) and await A.evaluate("T.at('transactions','m0').amount === 77"), "a clock that's behind doesn't lose changes")
            # erased on one device, with nothing waiting on the other
            await A.evaluate("(() => { S = freshData(); S.erasedAt = Date.now(); SyBase.clear(); save(); })()"); await settle(A, B)
            say(await B.evaluate("S.transactions.length === 0"), "erasing everything on purpose reaches the other device"); await A.context.close(); await B.context.close()
            # a save that arrived, but whose answer got lost: it's recognized, so nothing is counted twice
            A, B = await pair(); await settle(A, B)
            await A.evaluate("""async () => { LP().water[T.day] = 4; persist(); const f = window.fetch; window.fetch = async (u, o) => { const r = await f(u, o); if (o && o.method === "PUT") { window.fetch = f; throw new TypeError("Failed to fetch"); } return r; };
              await T.sync(); LP().water[T.day] = 5; persist(); }"""); await settle(A, B)
            say(await same(A, B) and await B.evaluate("LP().water[T.day] === 5"), "a save whose answer got lost isn't counted twice"); await A.context.close(); await B.context.close()
            # photos
            A, B = await pair(); await settle(A, B); px = "data:image/png;base64,iVBORw0KGgo="
            for g in (A, B): await g.evaluate("T.off = true")
            await A.evaluate("async px => { await putPhoto(T.at('transactions','t1'), px); persist(); }", px); await B.evaluate("async px => { await putPhoto(T.at('transactions','t2'), px); persist(); }", px)
            for g in (A, B): await g.evaluate("T.off = false")
            await settle(A, B); say(all([await g.evaluate("PhotoDB.all().then(o => Object.keys(o).sort().join() === 't1,t2')") for g in (A, B)]), "photos added on both are kept")
            # random run
            ok = True; info = ""
            for i in range(12):
                for g, t in ((A, "a"), (B, "b")): await g.evaluate("T.off = true"); await g.evaluate("([s, t]) => (" + RAND + ")(s, t)", [1000 + i * 7 + (t == "b") * 3, t])
                for g in (A, B): await g.evaluate("T.off = false")
                await settle(A, B)
                if not await same(A, B): ok = False; info = f"round {i} differs"; break
            ids = await A.evaluate("S.transactions.map(t => t.id)"); water = await A.evaluate("LP().water[T.day]"); made, gone = [], []
            for g in (A, B): made += await g.evaluate("window.made || []"); gone += await g.evaluate("window.gone || []")
            lost = [x for x in made if x not in ids and x not in gone]
            say(ok and not lost and len(ids) == len(set(ids)) and water == 24 and not A.errs + B.errs, "a random run: both devices end alike, nothing lost or doubled", (info, lost, water, A.errs + B.errs))
            # pairing code: drawn by the app, read back by the app's own scanner
            for own in ("", "https://sync.my-own-domain.example.com"):
                got = await A.evaluate("""async own => { SY.relay = own || LP_READER; const t = syncPairText(), i = new Image(); i.src = "data:image/svg+xml," + encodeURIComponent(qrSVG(t).replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" ')); await i.decode();
                  const r = await syncReadCode(i, 600, 600, await lpZxReady()), c = syncPairRead(r); return [r === t, !!c && syncNorm(c.phrase) === syncNorm(SY.phrase) && c.relay === (own || LP_READER), r]; }""", own)
                say(got[0] and got[1], f"pairing code reads back ({'own relay' if own else 'Vestige relay'})", got)
            say(await A.evaluate("!syncPairRead('https://example.com') && !syncPairRead('VESTIGE-PAIR:ABCD') && !syncPairRead('VESTIGE-PAIR:ABCD-EFGH-JKMN-PQRS|http://bad.example')"), "other codes aren't accepted")
            await b.close()
    finally: relay.kill()
    print("\nAll sync checks passed." if not bad else f"\n{bad} failed."); sys.exit(1 if bad else 0)
asyncio.run(main())
