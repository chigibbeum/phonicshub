// The "world" chosen on the settings page dresses every game: scenery, colors, title lettering and team characters.
// Load this file first in <head>. Colors and scenery are in themes.css, pictures in worlds/ (drawn by make-worlds.py).
{
const KEY = 'phonics-world', root = document.documentElement;
// id, name, title font, team characters (name, color). No characters = the four monsters
const WORLDS = [
  ['', 'Each game’s own'],
  ['monster', 'Monster Field', 'Lilita One', [['Bud', '#2a7a45'], ['Flick', '#a8431a'], ['Drip', '#1f5fb0'], ['Zap', '#5a3aa8']]],
  ['wizard', 'Wizard School', 'Berkshire Swash', [['Tom', '#8c1d38'], ['Grub', '#1f6b3f'], ['Hoot', '#274b8f'], ['Wisp', '#8a5a0c']]],
  ['kpop', 'K-Pop Stage', 'Righteous', [['Dot', '#c2257a'], ['Jax', '#2456b8'], ['Kit', '#0b7568'], ['Pip', '#b8481a']]],
  ['island', 'Island Village', 'Baloo 2', [['Gus', '#1f7a6e'], ['Bun', '#b83a68'], ['Peck', '#2b62b8'], ['Mitt', '#b0481f']]],
  ['cave', 'Crystal Cave', 'Pixelify Sans'], ['dragon', 'Dragon Sunset', 'Pixelify Sans'], ['city', 'Night City', 'Pixelify Sans']];
let now = ''; try { now = localStorage.getItem(KEY) || ''; } catch {}
if (!WORLDS.some(w => w[0] === now)) now = '';
const world = () => WORLDS.find(w => w[0] === now);
const font = w => `https://fonts.googleapis.com/css2?family=${w[2].replace(/ /g, '+')}${w[2] === 'Baloo 2' ? ':wght@700' : ''}&display=swap`;
const dress = () => {
  if (now) root.dataset.theme = now; else delete root.dataset.theme;
  if (now && !document.querySelector(`link[data-font="${now}"]`)) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = font(world()); l.dataset.font = now; document.head.append(l); }
};
document.write('<link rel="stylesheet" href="themes.css">'); dress();

// monsters.js asks for these: the same shape as its own list, or nothing
window.CAST = world()[3]?.map(([n, c], i) => [n, c, `<svg class="m" viewBox="0 -8 120 118" aria-hidden="true"><image href="worlds/${now}-${i + 1}.svg" y="-8" width="120" height="118"/></svg>`]);
// a team still using a character's name takes the new character's name. Names typed by the teacher stay
try {
  const o = JSON.parse(localStorage.getItem('team-doors')), all = ['Blip', 'Zug', 'Fizz', 'Nub', ...WORLDS.flatMap(w => (w[3] || []).map(c => c[0]))];
  if (Array.isArray(o?.names)) { o.names = o.names.map(n => all.includes(n) ? '' : n); localStorage.setItem('team-doors', JSON.stringify(o)); }
} catch {}

// settings page: the row of worlds goes into #worlds
document.addEventListener('DOMContentLoaded', () => {
  const box = document.getElementById('worlds'); if (!box) return;
  const draw = () => box.innerHTML = `<h2 id="wh">Choose a world</h2><div role="group" aria-labelledby="wh">${WORLDS.map(([id, n]) => `<button data-w="${id}" aria-pressed="${id === now}"><i class="${id || 'own'}"></i>${n}</button>`).join('')}</div>`;
  box.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    now = b.dataset.w; try { localStorage.setItem(KEY, now); } catch {}
    dress(); draw(); box.querySelector(`[data-w="${now}"]`).focus();
  });
  draw();
});
// going back to a page the browser kept in memory: dress it again if the world has changed since
addEventListener('pageshow', e => { let w = now; try { w = localStorage.getItem(KEY) || ''; } catch {} if (e.persisted && w !== now) location.reload(); });
}
