// The four monsters: name (easy to sound out), color, drawing. A world with its own characters (themes.js) replaces them
window.MONSTERS = (() => {
const eye = (x, y, r = 9) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#fff"/><circle cx="${x + 1}" cy="${y + 1}" r="${r * .5}" fill="#2a1420"/>`;
const mon = b => `<svg class="m" viewBox="0 0 120 110" aria-hidden="true">${b}</svg>`;
return window.CAST || [
  ['Blip', '#1f5fb0', mon(`<path d="M12 104q-6-78 48-86 54 8 48 86-12 6-18-4-10 10-20 0-10 10-20 0-10 10-20 0-6 10-18 4z" fill="#7fd0ff"/><path d="M60 18q-4-14 8-16" stroke="#7fd0ff" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="70" cy="3" r="7" fill="#ffc93c"/>${eye(46, 52, 12)}${eye(76, 52, 12)}<path d="M44 74q17 16 34 0z" fill="#17324d"/>`)],
  ['Zug', '#2a7a45', mon(`<path d="M28 34L14 4l32 18zM92 34l14-30-32 18z" fill="#fff3cf"/><path d="M14 104V56q0-40 46-40t46 40v48z" fill="#9bdc6a"/><path d="M34 104V78q0-14 26-14t26 14v26z" fill="#d8f5b4"/>${eye(60, 42, 15)}<path d="M40 74h40" stroke="#2a1420" stroke-width="5" stroke-linecap="round"/><path d="M46 74l6-11 6 11zM64 74l6-11 6 11z" fill="#fff"/>`)],
  ['Fizz', '#b9501a', mon(`<path d="M60 8l10 14 16-8 2 18 18 0-6 16 14 10-14 10 6 16-18 2 0 18H32V86l-18-2 6-16L6 58l14-10-6-16 18 0 2-18 16 8z" fill="#ffb347"/><circle cx="60" cy="60" r="32" fill="#ffd890"/>${eye(48, 52)}${eye(74, 52)}<path d="M44 70q17 20 34 0z" fill="#871b1a"/><path d="M56 82q6-6 12 0-6 4-12 0z" fill="#ff8d8d"/>`)],
  ['Nub', '#8a2f6b', mon(`<ellipse cx="26" cy="30" rx="13" ry="24" fill="#ff9ecb" transform="rotate(-24 26 30)"/><ellipse cx="94" cy="30" rx="13" ry="24" fill="#ff9ecb" transform="rotate(24 94 30)"/><ellipse cx="60" cy="70" rx="48" ry="38" fill="#ff9ecb"/>${eye(38, 60, 8)}${eye(60, 54, 10)}${eye(82, 60, 8)}<path d="M48 80q12 12 24 0" stroke="#5a1740" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="28" cy="78" r="7" fill="#ff6fae"/><circle cx="92" cy="78" r="7" fill="#ff6fae"/>`)]];
})();
