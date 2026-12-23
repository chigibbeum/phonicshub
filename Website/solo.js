// Shared by the games that check answers themselves (Frog Hop, Snake): setup choices, fair wrong letters, the sign with the word, the end lists.
// The page needs the picker's boxes, #mode #clue #caps #speed #n #voice #wbox #cbox #abox #nbox #vbox #count #start, #sign #dots, and the end lists.
// S is saved under key. modes: the three choices. counts: the text for the letter modes. see: what to do after a sign button
window.Solo = ({ S, key, modes, counts, see }) => {
  const $ = i => document.getElementById(i), { shuffle, rnd } = Bits;
  try { const o = JSON.parse(localStorage.getItem(key)); if (o && Array.isArray(o.skills) && Array.isArray(o.off)) Object.assign(S, o); } catch {}
  const CLUE = [['hear', 'Picture or voice', 'Uses words that have a picture or can be read aloud.'], ['look', 'Look, then spell', 'The word shows for 3 seconds, then hides. Works for every word.']];
  const VOICE = [['computer', 'Computer', 'Reads whole words.'], ['mine', 'My recordings', 'Plays what you recorded in Word Train. The computer reads the rest.'], ['teacher', 'No voice', 'The game stays quiet. You can say the words.']];

  /* setup: words that start with a capital (Sam) are left out */
  const small = window.WORDS.filter(x => x.w === x.w.toLowerCase());
  const pk = Picker({ S, words: small, first: 2, letters: false, changed: () => setup() });
  const opts = (id, a, v) => $(id).innerHTML = a.map(([k, t, d]) => pk.btn(k, k === v, `${t}${d ? `<small>${d}</small>` : ''}`)).join('');
  for (const k of ['mode', 'clue', 'caps', 'speed', 'voice']) pk.on(k, v => S[k] = v);
  pk.on('n', v => S.n = +v);
  const picked = () => pk.chosen().filter(x => !S.off.includes(x.w));
  const usable = x => S.clue === 'look' || x.p || Sound.canSay(x.w, S.voice);
  function setup() {
    pk.render(); const sp = S.mode === 'spell', all = picked(), p = all.filter(usable), no = all.length - p.length;
    opts('mode', modes, S.mode); opts('clue', CLUE, S.clue); opts('voice', VOICE, S.voice);
    opts('caps', [['small', 'Small: a b c'], ['big', 'Capital: A B C']], S.caps); opts('speed', [['slow', 'Slow'], ['medium', 'Medium'], ['fast', 'Fast']], S.speed); opts('n', [5, 8, 12].map(n => [n, n]), S.n);
    for (const i of ['wbox', 'cbox', 'nbox', 'vbox']) $(i).hidden = !sp; $('abox').hidden = sp;
    $('count').textContent = !sp ? counts[S.mode] : !all.length ? 'Choose at least one group of words.' : `${p.length} word${p.length === 1 ? '' : 's'} ready.${no ? ` ${no} more have no picture or voice. Choose “Look, then spell” to use them.` : ''}`;
    $('start').disabled = sp && !p.length;
    try { localStorage.setItem(key, JSON.stringify(S)); } catch {}
  }
  const words = () => shuffle(picked().filter(usable)).slice(0, S.n);

  /* letters. y can be both, so it is not sorted */
  const VOW = [...'aeiou'], CON = [...'bcdfghjklmnpqrstvwxz'], ABC = [...Bits.ABC], FIVES = [[0, 5], [5, 10], [10, 15], [15, 20], [20, 26]];
  const BASE = [...VOW.map(l => [l, l]), ...[...'bdfghjlmnprst'].map(l => [l, l]), ['c', 'k']];
  const isV = c => Sound.VOWELS.includes(c[1]) || VOW.includes(c[0]);
  const cased = l => S.caps === 'big' ? l.toUpperCase() : l;
  function wrongParts(x, i) {
    const c = x.c[i], rest = x.c.slice(i).map(a => a[0]).join(''), long = c[1] === '', seen = new Set(), known = small.filter(y => !x.l || (y.l && y.l <= x.l));
    // never offer the same sound spelled another way, or a piece the word really starts with here (s for sh)
    const fair = a => a[1] !== '-' && !rest.startsWith(a[0]) && (long ? a[1] === '' : a[1] !== '' && a[1] !== c[1] && isV(a) === isV(c)) && !seen.has(a[0]) && seen.add(a[0]);
    const all = shuffle([...known.flatMap(y => y.c), ...(long ? [] : BASE)]).filter(fair), like = a => (a[0].length > 1) === (c[0].length > 1);
    return [...all.filter(like), ...all.filter(a => !like(a))].slice(0, 3).map(a => a[0]);
  }

  /* the sign. x: word or nothing, got: letters so far, n: how many in all, all: show the whole word, old: the letter before */
  const tile = (t, cls) => `<span class="tile ${cls}">${t}</span>`;
  function sign({ x, got, n, all, old, text, more = '' }) {
    const tiles = Array.from({ length: n }, (_, i) => {
      const s = x?.c[i][1], t = got[i] || (all && x ? x.c[i][0] : ''); if (!t) return i === got.length ? tile('?', 'q') : tile('&nbsp;', 'w');
      return tile(t, x ? (x.k[0] === 'long' ? '' : s === '-' ? 's' : isV([t, s]) ? 'v' : '') : VOW.includes(t.toLowerCase()) ? 'v' : ''); }).join('');
    const hear = x && Sound.canSay(x.w, S.voice) ? '<button data-a="hear">Hear it</button>' : '', peek = x && !all ? '<button data-a="peek">See the word</button>' : '';
    $('sign').innerHTML = `${x?.p ? `<span class="pic">${x.p}</span>` : ''}<div class="tiles">${old ? tile(old, 'old') : ''}${tiles}</div><p id="msg" role="status">${text}</p>${hear || peek || more ? `<div class="steps">${hear}${peek}${more}</div>` : ''}`;
  }
  $('sign').addEventListener('click', e => { const a = e.target.closest('button')?.dataset.a; if (a) see(a); });
  const dots = (r, n, what) => { $('dots').innerHTML = Array.from({ length: n }, (_, i) => `<i class="${i < r ? 'ok' : i === r ? 'cur' : ''}"></i>`).join(''); $('dots').setAttribute('aria-label', `${what} ${r + 1} of ${n}`); };

  const show = id => { for (const m of ['setup', 'play', 'end']) $(m).hidden = m !== id; scrollTo(0, 0); };
  function results(title, ok, miss) {
    const li = s => [...s].sort().map(w => `<li>${w}</li>`).join(''), sp = S.mode === 'spell'; for (const w of miss) ok.delete(w);
    $('endt').textContent = title; $('okh').textContent = sp ? 'Spelled with no mistakes' : 'Letters you know'; $('okw').innerHTML = li(ok); $('agw').innerHTML = li(miss);
    $('okbox').hidden = !ok.size; $('agbox').hidden = !miss.size; $('retry').hidden = !sp || !miss.size;
    show('end'); $('endt').focus({ preventScroll: true });
  }
  const again = miss => shuffle(small.filter(x => miss.has(x.w)));
  const quit = () => { Sound.stop(); setup(); show('setup'); };
  const full = () => { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen?.().catch(() => {}); };
  const fresh = () => { if (!$('setup').hidden) setup(); };
  setup(); Sound.onVoices(fresh); Sound.ready.then(fresh);
  return { $, rnd, shuffle, words, again, VOW, CON, ABC, FIVES, cased, wrongParts, sign, dots, show, results, quit, full };
};
