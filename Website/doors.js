// Shared by the door games: 24 doors, the question behind each one, and the teacher's "Got it / Missed it".
// The page needs #board #ask #kbox #kinds #voice #count #start and the picker's boxes.
window.Doors = ({ S, key, gifts, icons, canOpen = () => true, judged, setup: more = () => {} }) => {
  const $ = i => document.getElementById(i), rnd = n => Math.random() * n | 0;
  const { shuffle, ABC, words, isV, hole, tiles, pic } = window.Bits, COLORS = ['#cf2f45','#1b6fb8','#1d6b5b','#8a4fa3','#c2571a','#0f7f8c'];
  const KINDS = [['read','Read it','The word appears. Students read it aloud.'],['spell','Spell it','Students hear the word or see a picture, then write it.'],['miss','Missing sound','One part of the word is hidden. Which sound is it?']];
  const VOICE = [['teacher','Me, live','The game stays quiet. You say the words.'],['mine','My recordings','Plays the sounds and words you recorded in Word Train.'],['computer','Computer','Reads whole words.']];
  try { const o = JSON.parse(localStorage.getItem(key)); if (o && Array.isArray(o.skills)) Object.assign(S, o); } catch {}

  /* setup */
  const pk = Picker({ S, words, first: 1, letters: true, changed: () => setup() }), { btn, flip } = pk;
  const playable = () => pk.chosen().filter(x => !S.off.includes(x.w));
  const list = (id, a, on) => $(id).innerHTML = a.map(([v, t, d]) => btn(v, on(v), `${t}${d ? `<small>${d}</small>` : ''}`)).join('');
  pk.on('kinds', v => { const k = flip(S.kinds, v); if (k.length) S.kinds = k; }); pk.on('voice', v => S.voice = v);
  const keep = () => { try { localStorage.setItem(key, JSON.stringify(S)); } catch {} };
  function setup() {
    pk.render(); const p = playable(), real = p.filter(x => !x.letter);
    list('kinds', KINDS, v => S.kinds.includes(v)); list('voice', VOICE, v => S.voice === v); const wait = more(); // a page can hold the start button back with a message
    $('kbox').hidden = p.length > 0 && !real.length;
    const clue = real.filter(x => x.p || Sound.canSay(x.w, S.voice)).length;
    $('count').textContent = !p.length ? 'Choose at least one group of words.' : real.length && clue < real.length && S.kinds.some(k => k !== 'read') ? `${p.length} words ready. ${clue} have a picture or voice for spelling; the class reads the rest.` : `${p.length} ${real.length ? 'words' : 'letters'} ready`;
    $('start').disabled = !p.length || !!wait; if (wait) $('count').textContent = wait; keep();
  }

  /* doors */
  const D = { phase: 'over' };
  // carry: words missed on another day, mixed in early
  function start(carry = []) {
    const old = carry.map(w => words.find(x => x.w === w)).filter(Boolean);
    Object.assign(D, { words: playable(), bag: [], turn: 0, back: old.map((x, i) => ({ x, at: 2 + i * 2 })), ok: new Set(), miss: new Set(old.map(x => x.w)), last: null, cur: null }); fill(); board(); }
  function fill() { const s = shuffle([...Array(24).keys()]); D.gift = {}; D.open = {}; for (const g in gifts) s.splice(0, gifts[g][0]).forEach(i => D.gift[i] = g); }
  function draw() {
    $('board').innerHTML = Array.from({ length: 24 }, (_, i) => { const n = 'ABCDEF'[i % 6] + ((i / 6 | 0) + 1), o = D.open[i];
      return `<button class="door" data-i="${i}" style="--c:${COLORS[i % 6]}" ${o ? `disabled aria-label="${n}, opened">${icons[o]}` : `aria-label="Door ${n}">${n}`}</button>`; }).join('');
  }
  function board() { D.phase = 'doors'; $('ask').hidden = true; $('board').hidden = false; if (Object.keys(D.open).length === 24) fill(); draw(); }
  function word() {
    D.turn++;
    const r = D.back.findIndex(b => b.at <= D.turn);
    if (r >= 0) return [D.back[r].x, D.back = D.back.filter((_, i) => i !== r)][0];
    if (!D.bag.length) D.bag = shuffle(D.words);
    let x = D.bag.pop(); if (x === D.cur && D.bag.length) { D.bag.unshift(x); x = D.bag.pop(); }
    return x;
  }
  function kind(x) {
    if (x.letter) {
      const k = S.by === 'lesson' ? ['vc','vc','next','case'] : [...(S.skills.includes('vc') ? ['vc','vc'] : []), ...(S.skills.includes('abc') ? ['next','case'] : [])];
      return shuffle(k.filter(a => a !== 'vc' || x.k.includes('vc')))[0] || 'case';
    }
    const clue = x.p || Sound.canSay(x.w, S.voice);
    return shuffle(S.kinds.filter(k => k === 'read' || (clue && (k === 'spell' || (x.k[0] !== 'long' && x.c.length > 1)))))[0] || 'read';
  }
  $('board').addEventListener('click', e => {
    const b = e.target.closest('.door'); if (!b || b.disabled || D.phase !== 'doors' || !canOpen()) return;
    const x = word(), again = D.miss.has(x.w); Object.assign(D, { door: +b.dataset.i, cur: x, kind: kind(x), phase: 'ask', g: D.gift[b.dataset.i] });
    Sound.fx.tap(); ask(again); if (D.kind === 'spell' || D.kind === 'miss') Sound.word(x.w, S.voice);
  });
  function ask(again) {
    const x = D.cur, k = D.kind, i = ABC.indexOf(x.w), say = Sound.canSay(x.w, S.voice) && (k === 'spell' || k === 'miss');
    const text = { read: 'Read the word.', spell: 'Write the word.', miss: 'Which sound is missing?', vc: 'Vowel or consonant?', next: 'Which letter is missing?', case: 'What is the lowercase letter?' }[k];
    const seq = () => { const s = Math.max(0, Math.min(22, i - 1 - rnd(2))); return ABC.slice(s, s + 4).split('').map(l => l === x.w ? '<span class="tile q">?</span>' : `<span class="tile">${l.toUpperCase()}</span>`).join(''); };
    const body = { read: () => x.w, spell: () => pic(x) || 'Listen!', miss: () => pic(x) + tiles(x, hole(x)), vc: () => x.w, next: () => `<div class="tiles">${seq()}</div>`, case: () => x.w.toUpperCase() }[k]();
    const hint = k === 'read' ? x.p : k === 'spell' || k === 'miss';
    $('ask').innerHTML = `${D.g ? `<p class="sun">${gifts[D.g][1]}</p>` : ''}<p id="say" role="status">${again ? 'This one is back. ' : ''}${text}</p><div class="show">${body}</div><p id="hintp" hidden></p><div class="steps">${say ? '<button data-a="hear">Hear the word</button>' : ''}${hint ? '<button data-a="hint">Give a hint</button>' : ''}<button class="big" data-a="show">Show the answer</button></div>`;
    $('board').hidden = true; $('ask').hidden = false; $('ask').querySelector('.big').focus({ preventScroll: true });
  }
  function reveal(quiet) {
    D.phase = 'judge'; const x = D.cur, k = D.kind; if (!x.letter && !quiet) Sound.word(x.w, S.voice);
    const body = k === 'vc' ? `${tiles(x)}<span style="font-size:.5em">${isV(x.c[0]) ? 'vowel' : 'consonant'}</span>` : k === 'next' ? `<span class="tile">${x.w.toUpperCase()}</span>` : k === 'case' ? `${x.w.toUpperCase()} ${x.w}` : tiles(x) + pic(x);
    $('ask').innerHTML = `<p id="say" role="status">${x.letter ? '' : `The word is <span class="word">${x.w}</span>. `}Did they get it?</p><div class="show">${body}</div><div class="steps"><button data-a="no" class="no">Missed it</button><button class="big" data-a="yes">Got it!</button></div>`;
    $('board').hidden = true; $('ask').hidden = false; $('ask').querySelector('.big').focus({ preventScroll: true });
  }
  function judge(ok) {
    const w = D.cur.w; D.last = { ok: new Set(D.ok), miss: new Set(D.miss), back: [...D.back], open: { ...D.open }, gift: D.gift };
    D.open[D.door] = ok ? 'ok' : 'no';
    if (ok) { D.ok.add(w); D.miss.delete(w); Sound.fx.good(); } else { D.miss.add(w); D.ok.delete(w); D.back.push({ x: D.cur, at: D.turn + 3 }); Sound.fx.bad(); }
    if (judged(ok, D.g)) { D.phase = 'over'; Sound.stop(); return; }
    board(); $('board').querySelector('.door:not(:disabled)').focus({ preventScroll: true });
  }
  // take back the last "Got it" or "Missed it" and ask again
  function undo() { if (!D.last) return false; Object.assign(D, D.last); D.last = null; reveal(true); return true; }
  $('ask').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b || !canOpen()) return; const a = b.dataset.a, x = D.cur;
    if (a === 'show' && D.phase === 'ask') reveal(); else if (D.phase === 'judge' && (a === 'yes' || a === 'no')) judge(a === 'yes'); else if (a === 'hear') Sound.word(x.w, S.voice);
    else if (a === 'hint') { b.disabled = true; if (D.kind === 'read') $('ask').querySelector('.show').insertAdjacentHTML('beforeend', pic(x)); else { const n = x.c[hole(x)]?.[0].length; $('hintp').hidden = false; $('hintp').textContent = D.kind === 'spell' ? `It starts with “${x.c[0][0][0]}” and has ${x.w.length} letters.` : `The hidden part has ${n === 1 ? '1 letter' : n + ' letters'}.`; } }
    else if (b.dataset.s) Sound.sound(b.dataset.s, S.voice);
  });
  /* end screen word lists: #okbox #okw #agbox #agw */
  function results() { const li = s => [...s].map(w => `<li>${w}</li>`).join(''); $('okw').innerHTML = li(D.ok); $('agw').innerHTML = li(D.miss); $('okbox').hidden = !D.ok.size; $('agbox').hidden = !D.miss.size; }
  const show = id => { for (const m of ['setup','play','end']) $(m).hidden = m !== id; scrollTo(0, 0); };
  const full = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.().catch(() => {});
  const quit = () => { D.phase = 'over'; Sound.stop(); setup(); show('setup'); };
  const fresh = () => { if (!$('setup').hidden) setup(); };
  setup(); Sound.onVoices(fresh); Sound.ready.then(fresh);
  return Object.assign(D, { start, board, undo, results, show, full, quit, setup, keep, list, on: pk.on, btn });
};
