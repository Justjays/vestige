#!/usr/bin/env python3
"""No gaps: opens every computer page with several sets of data and fails if any part leaves an empty hole.

  python3 tools/qa/gap_check.py            # exits 1 and lists each gap
  CHROME=/usr/bin/google-chrome python3 tools/qa/gap_check.py

It looks for: side by side parts that end at different heights, a last row that isn't full, and a card stretched
well past what's in it. It also opens rows, since that changes heights. Fix gaps in lvPage (site/index.html), not page by page.
Left out on purpose: calendars, whose last week can stop early, Job hunt's board, where an empty column means no jobs at that stage, and centered "nothing yet" messages.
"""
import asyncio, functools, http.server, os, sys, threading
from playwright.async_api import async_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site")
WIDTHS = [int(x) for x in os.environ.get("W", "1040,1250,1700").split(",")]
PAGES = ["dashboard", "plans", "rewind", "budget", "bills", "transactions", "goals", "networth", "reports", "household", "garage", "vault", "lifetoday", "health", "lifefood", "liferecipes", "lifehabits", "people", "career", "learn", "play", "settings"]
DATA = {   # what's in the app: the sample as it is, almost nothing, and lots that needs attention
  "sample": "",
  "sparse": "S.bills = S.bills.slice(0, 1); S.goals = S.goals.slice(0, 1); S.plans = []; delete S.bnplLimits; S.transactions = S.transactions.slice(-12);",
  "needs": "S.bills = S.bills.slice(0, 3); S.categories.slice(0, 5).forEach(c => { c.limit = 5; c.budget = 5; c.amount = 5; });",
}
FIND = r"""() => {
  const v = document.querySelector('#view'), out = [], box = e => e.getBoundingClientRect();
  const shown = e => { if (!e.checkVisibility({contentVisibilityAuto: true, visibilityProperty: true})) return false; const r = box(e); return r.width > 30 && r.height > 8 && !/absolute|fixed/.test(getComputedStyle(e).position); };
  const name = e => (String(e.className.baseVal ?? e.className).trim().split(/\s+/)[0] || e.tagName) + ' "' + (e.innerText || '').trim().slice(0, 24).replace(/\n/g, ' ') + '"';
  const low = e => { let b = 0, n; const w = document.createTreeWalker(e, 5), R = document.createRange(); while ((n = w.nextNode())) { let q; if (n.nodeType === 3) { if (!n.data.trim()) continue; R.selectNodeContents(n); q = R.getBoundingClientRect(); } else { const c = getComputedStyle(n); if (!/^(svg|canvas|img|button|input|select|textarea)$/i.test(n.tagName) && c.backgroundColor === 'rgba(0, 0, 0, 0)' && c.borderBottomWidth === '0px') continue; q = box(n); } if (q.height) b = Math.max(b, q.bottom); } return b; };
  for (const p of [v, ...v.querySelectorAll('*')]) {
    if (p.closest('svg, .cal-grid, .rw-act, .xt-kb, button, summary, .drow') || !/grid|flex/.test(getComputedStyle(p).display)) continue;
    const K = [...p.children].filter(shown), R = K.map(box), rows = []; if (K.length < 2) continue;
    R.forEach((r, i) => { const q = rows.find(q => Math.abs(q.top - r.top) < 6); q ? q.i.push(i) : rows.push({top: r.top, i: [i]}); });
    for (const q of rows) { if (q.i.length < 2 || Math.max(...q.i.map(i => R[i].height)) < 110 || Math.min(...q.i.map(i => R[i].width)) < 200) continue; const end = Math.max(...q.i.map(i => R[i].bottom));
      for (const i of q.i) { const d = end - R[i].bottom; if (d > 10) out.push(`${name(K[i])} ends ${Math.round(d)}px short`); else if (q.i.length === 2 && !K[i].matches('.pg-col') && !K[i].querySelector('.empty')) { const e = R[i].bottom - low(K[i]) - parseFloat(getComputedStyle(K[i]).paddingBottom); if (e > 44) out.push(`${name(K[i])} has ${Math.round(e)}px empty at the bottom`); } } }
    if (getComputedStyle(p).display.includes('grid') && rows.length > 1) { const r = q => Math.max(...q.i.map(i => R[i].right)), l = rows.at(-1), d = Math.max(...rows.map(r)) - r(l); if (d > 200 && R[l.i[0]].height > 50) out.push(`${name(p)} last row stops ${Math.round(d)}px early`); }
  } return out; }"""
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

async def main():
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    bad, seen = {}, 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
        for w in WIDTHS:
            for data, code in DATA.items():
                c = await b.new_context(viewport={"width": w, "height": 1000}, service_workers="block", reduced_motion="reduce"); g = await c.new_page()
                g.on("pageerror", lambda e: bad.setdefault(f"script error: {e}", set()).add("any"))
                await g.clock.set_fixed_time("2026-12-23T15:00:00"); await g.goto(f"http://127.0.0.1:{srv.server_port}/"); await g.wait_for_function("typeof actions === 'object' && typeof render === 'function'")
                await g.evaluate("actions.loadDemo()"); await g.evaluate("() => {" + code + " save(); render(); }"); await g.wait_for_timeout(1500)
                await g.add_style_tag(content="*,*::before,*::after{animation:none!important;transition:none!important}")
                async def look(where):
                    nonlocal seen; seen += 1
                    for m in await g.evaluate(FIND): bad.setdefault(f"{where}: {m}", set()).add(f"{w} wide, {data}")
                for v in PAGES:
                    go = "v => { document.querySelector('dialog[open]')?.close(); actions.go(v); scrollTo(0, 0); }"; await g.evaluate(go, v); await g.wait_for_timeout(120)
                    tabs = await g.evaluate("[...document.querySelectorAll('#view > .seg.act-tabs > button')].filter(b => !['pgTab', 'repTab', 'hlGo'].includes(b.dataset.act)).map(b => [b.dataset.act, b.dataset.id])") or [None]
                    for t in tabs:
                        if t: await g.evaluate(go, v); await g.evaluate("([a, i]) => document.querySelector(`#view > .seg.act-tabs > button[data-act=\"${a}\"][data-id=\"${i}\"]`)?.click()", t); await g.wait_for_timeout(120)
                        at = v + (" / " + t[1] if t else ""); await look(at)
                        if data != "sparse":
                            for k in range(min(5, await g.evaluate("[...document.querySelectorAll('#view details')].filter(x => x.checkVisibility()).length"))):
                                flip = "([k, on]) => { const d = [...document.querySelectorAll('#view details')].filter(x => x.checkVisibility())[k]; if (d) d.open = on; }"
                                await g.evaluate(flip, [k, True]); await g.wait_for_timeout(60); await look(at + ", row open"); await g.evaluate(flip, [k, False]); await g.wait_for_timeout(40)
                await c.close()
        await b.close()
    for m, where in sorted(bad.items()): print("  GAP ", m, "·", "; ".join(sorted(where)[:3]))
    print(f"{len(bad)} gaps in {seen} views." if bad else f"No gaps in {seen} views."); sys.exit(1 if bad else 0)
asyncio.run(main())
