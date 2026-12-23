// Shared by every game: choose words by camp lesson or by phonics skill.
// The page needs #by #lessonbox #lessons #mix #skills #exact. S holds the choices: by, lesson, mix, skills, off.
window.Picker = ({ S, words, first, changed, letters }) => {
  const $ = i => document.getElementById(i);
  const GROUPS = [
    ...(letters ? [['Alphabet', [['vc','vowel or consonant'],['abc','A to Z']]]] : []),
    ['By letters', [['s1','s a t p i n'],['s2','+ m d g o c k'],['s3','+ e u r h b'],['s4','+ f l j v w'],['s5','+ x y z qu']]],
    ['Short vowels', [['2.1','a: cat'],['2.2','i: sit'],['2.3','o: dog'],['2.4','u: sun'],['2.5','e: bed'],['2.6','ll, ss, ff, gg']]],
    ['Letter teams', [['3.1','sh'],['3.2','ch, tch'],['3.3','th: thin'],['3.4','th: this'],['3.5','wh'],['3.6','ck'],['3.7','ng, nk']]],
    ['Blends', [['4.1','l: black'],['4.2','r: drum'],['4.3','s: stop'],['4.4','ending: hand'],['4.5','three letters: spring']]],
    ['Magic E', [['5.1','a_e: cake'],['5.2','i_e: bike'],['5.3','o_e: bone'],['5.4','u_e: cube'],['5.5','e_e: these']]],
    ['Long vowels', [['6.1','open: go, me'],['6.2','ee, ea'],['6.3','ai, ay'],['6.4','oa, ow'],['6.5','igh, ie'],['6.6','y: my'],['6.7','oo: moon'],['6.8','oo: book'],['6.9','ue, ew, ui'],['6.10','old, ind']]],
    ['Vowels with r', [['7.1','ar'],['7.2','or, ore'],['7.3','er, ir, ur'],['7.7','air, ear: bear'],['7.8','ear: year']]],
    ['More vowels', [['7.4','ou, ow: cow'],['7.5','oi, oy'],['7.6','aw, al: ball'],['7.9','after w: want']]],
    ['Longer words', [['long','rab-bit']]]];
  const BY = [['lesson','Camp lessons','Choose today’s lesson.' + (first > 1 ? ` This game starts at Lesson ${first}.` : '')],['skill','Phonics skills','Choose any sounds, in any order.']];
  S.skills = S.skills.filter(k => GROUPS.some(g => g[1].some(x => x[0] === k)));
  if (S.lesson < first) S.lesson = first;
  const inLesson = x => { const L = window.LESSONS.find(l => l.n === S.lesson); return x.l === L.n || (!x.letter && x.l > 0 && (L.all || (S.mix && x.l < L.n))); };
  const chosen = () => words.filter(x => S.by === 'lesson' ? inLesson(x) : x.k.some(k => S.skills.includes(k)));
  const btn = (v, on, html) => `<button data-v="${v}" aria-pressed="${on}">${html}</button>`;
  const flip = (a, v) => a.includes(v) ? a.filter(x => x !== v) : [...a, v];
  const on = (id, f) => $(id).addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    f(b.dataset.v); changed(); [...$(id).querySelectorAll('button')].find(x => x.dataset.v === b.dataset.v)?.focus();
  });
  on('by', v => S.by = v); on('lessons', v => S.lesson = +v); on('mix', () => S.mix = !S.mix);
  on('skills', v => S.skills = flip(S.skills, v)); on('exact', v => S.off = flip(S.off, v));
  function render() {
    const les = S.by === 'lesson';
    $('by').innerHTML = BY.map(([v, t, d]) => btn(v, S.by === v, `${t}<small>${d}</small>`)).join('');
    $('lessonbox').hidden = !les; $('skills').hidden = les;
    $('lessons').innerHTML = window.LESSONS.filter(l => l.n >= first).map(l => btn(l.n, S.lesson === l.n, `Lesson ${l.n}<small>${l.t}</small>`)).join('');
    $('mix').innerHTML = S.lesson > 2 && S.lesson < 19 ? btn('mix', S.mix, 'Mix in words from earlier lessons') : '';
    $('skills').innerHTML = GROUPS.map(([n, l]) => `<div class="row"><span>${n}</span>${l.map(([k, t]) => btn(k, S.skills.includes(k), t)).join('')}</div>`).join('');
    $('exact').innerHTML = chosen().map(x => btn(x.w, !S.off.includes(x.w), x.w)).join('') || 'Choose some sounds first.';
  }
  return { render, chosen, btn, flip, on };
};
