// Three small things: the fade under the top bar, the side list that follows you, and the pictures on the home page.
// Without this script every link and page still works.
const bar = document.querySelector('.site');
const rail = document.querySelector('.rail');
const calm = matchMedia('(prefers-reduced-motion:reduce)');
const items = rail ? [...rail.querySelectorAll('a')].map((a) => [a, document.getElementById(a.hash.slice(1))]) : [];
let box, held = 0;
function light(a) {
  if (!box) { box = document.createElement('i'); rail.prepend(box); }
  const at = items.findIndex(([x]) => x === a);
  items.forEach(([x], n) => { x.classList.toggle('on', n === at); x.classList.toggle('past', n < at); if (n === at) x.setAttribute('aria-current', 'true'); else x.removeAttribute('aria-current'); });
  box.style.height = a.offsetTop + a.offsetHeight / 2 - items[0][0].offsetHeight / 2 + 'px';
}
function follow() {
  bar.classList.toggle('stuck', scrollY > 8);
  if (!rail || !rail.offsetParent || Date.now() < held) return;
  let on = items[0][0]; const line = innerHeight * .34;
  for (const [a, s] of items) if (s.getBoundingClientRect().top <= line) on = a;
  if (scrollY > 40 && scrollY + innerHeight >= document.documentElement.scrollHeight - 4) on = items.at(-1)[0];
  light(on);
}
let tick = 0;
addEventListener('scroll', () => { tick ||= requestAnimationFrame(() => { tick = 0; follow(); }); }, { passive: true });
addEventListener('resize', follow);
// the item you click stays lit, even when the page is too short to bring its part to the top
rail?.addEventListener('click', (e) => { const a = e.target.closest('a'); if (a) { light(a); held = Date.now() + (calm.matches ? 100 : 1000); } });
follow(); document.fonts?.ready.then(follow);

const pick = document.querySelector('.pick');
if (pick) {
  const tabs = [...pick.querySelectorAll('button')], mark = document.createElement('i'); pick.prepend(mark);
  const place = () => { const t = tabs.find((x) => x.ariaSelected === 'true'); mark.style.cssText = `width:${t.offsetWidth}px;height:${t.offsetHeight}px;transform:translateX(${t.offsetLeft}px)`; };
  const show = (t) => { tabs.forEach((x) => { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; }); place(); };
  pick.addEventListener('click', (e) => { const t = e.target.closest('button'); if (t) show(t); });
  pick.addEventListener('keydown', (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; const t = tabs[(tabs.indexOf(document.activeElement) + d + tabs.length) % tabs.length]; show(t); t.focus(); });
  addEventListener('resize', place); place(); document.fonts?.ready.then(place);
}
