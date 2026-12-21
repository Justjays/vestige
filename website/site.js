// Small-window menu. Without this script the links simply stay visible.
document.documentElement.classList.add('js');
const menuBtn = document.querySelector('.menu-btn');
const menu = document.getElementById('site-links');
if (menuBtn && menu) {
  const setOpen = (open) => { menu.classList.toggle('open', open); menuBtn.setAttribute('aria-expanded', String(open)); };
  menuBtn.addEventListener('click', () => setOpen(!menu.classList.contains('open')));
  menu.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.classList.contains('open')) { setOpen(false); menuBtn.focus(); } });
  document.addEventListener('click', (e) => { if (!e.target.closest('.top')) setOpen(false); });
  matchMedia('(min-width: 861px)').addEventListener('change', (e) => { if (e.matches) setOpen(false); });
}
