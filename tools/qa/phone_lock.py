#!/usr/bin/env python3
"""The phone design is locked. Compares every phone page with the approved version (a saved commit), pixel by pixel.

  python3 tools/qa/phone_lock.py     # exit 1 if any phone page looks different

The sample pay later purchases came after the lock, so both sides leave them out.
Run it after any change, desktop work included. If the owner approves a new phone design, set LOCK to that commit.
"""
import asyncio, io, subprocess, sys, tempfile, threading, http.server, functools, os, shutil
from PIL import Image, ImageChops
from playwright.async_api import async_playwright
LOCK = "9c1e002c1e3ba8ed15a19d4776c913ebec807e90"   # phone design approved Dec 22, 2026; Dec 23, at the owner's request: no quick transaction buttons, top bar fades into the page, new pages behind the icons on Home, Net worth, Journal and Career; one line per row on every list page; Threads in place of Focus; no look switch on Bills; Dec 26: the ring on Reports; Dec 28: Glass, for everyone; Dec 29: the Glass icon; Dec 30: Quick add under Home's balance card, then the visual fixes (month strip, chart labels, icon row names, add buttons, Eat's week); Dec 31: rings on list rows, no box inside a card
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PAGES = ["dashboard", "plans", "rewind", "budget", "bills", "transactions", "goals", "networth", "reports", "household", "garage", "vault", "lifetoday", "health", "lifefood", "liferecipes", "lifehabits", "people", "career", "learn", "play", "settings", "more"]
SEED = "(() => { let s = 7; Math.random = () => (s = (s * 16807) % 2147483647) / 2147483647; })()"
CALM = "*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}.toast,#toast,.ab-ver,#appFoot{display:none!important}"

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve(d):
    s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=d)); threading.Thread(target=s.serve_forever, daemon=True).start(); return s.server_port

async def shots(browser, port, w):
    c = await browser.new_context(viewport={"width": w, "height": 844}, has_touch=True, is_mobile=True, service_workers="block", reduced_motion="reduce"); g = await c.new_page()
    await g.clock.set_fixed_time("2026-12-22T15:00:00"); await g.add_init_script(SEED)
    await g.goto(f"http://127.0.0.1:{port}/"); await g.wait_for_function("typeof actions==='object'&&typeof render==='function'"); await g.evaluate("actions.loadDemo()"); await g.evaluate("S.plans = []; delete S.bnplLimits; save(); render()"); await g.wait_for_timeout(3000); await g.add_style_tag(content=CALM); out = {}
    async def snap(n): await g.wait_for_timeout(200); out[n] = Image.open(io.BytesIO(await g.screenshot())).convert("RGB")
    for v in PAGES:
        await g.evaluate(f"(document.querySelector('dialog[open]')||{{close(){{}}}}).close(); actions.{'avMenu()' if v == 'more' else f'go({v!r})'}; window.scrollTo(0,0)"); await snap(v)
        await g.evaluate("window.scrollTo(0, 900)"); await snap(v + " scrolled")
    for t in ("Home", "Money", "House", "You", "Growth"): await g.evaluate(f"actions.go('bills'); secGo('{t}')"); await snap("icons: " + t)
    await g.evaluate("actions.go('bills'); actions.plusMenu()"); await snap("plus menu"); await c.close(); return out

async def main():
    old = tempfile.mkdtemp(); subprocess.run(f"git -C '{ROOT}' archive {LOCK} site | tar -x -C '{old}'", shell=True, check=True); bad = []
    async with async_playwright() as p:
        b = await p.chromium.launch(); A, B = serve(os.path.join(old, "site")), serve(os.path.join(ROOT, "site"))
        for w in (390, 360):
            x, y = await shots(b, A, w), await shots(b, B, w)
            for n in x:
                d = ImageChops.difference(x[n], y[n]).convert("L").point(lambda v: 255 if v > 12 else 0); box = d.getbbox()
                if box and d.histogram()[255] > 80: bad.append(f"{w} wide, {n}: differs in {box}")   # a few edge pixels can shimmer between two runs of the same page
        await b.close()
    shutil.rmtree(old); print("\n".join("  CHANGED  " + m for m in bad) or f"Phone design matches {LOCK} on every page."); sys.exit(1 if bad else 0)
asyncio.run(main())
