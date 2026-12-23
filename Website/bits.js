// Shared by the games: letters as extra "words", colored sound tiles, and small helpers. Load after words.js and sound.js.
window.Bits = (() => {
  const rnd = n => Math.random() * n | 0;
  const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ABC = 'abcdefghijklmnopqrstuvwxyz';
  // letters are only for Lesson 1 and the Alphabet skills. y can be both, so it is never asked as vowel or consonant
  const words = [...[...ABC].map(l => ({ w: l, k: l === 'y' ? ['abc'] : ['abc', 'vc'], l: 1, c: [[l, '']], letter: true })), ...window.WORDS];
  const isV = c => Sound.VOWELS.includes(c[1]) || (c[1] === '' && 'aeiou'.includes(c[0]));
  const hole = x => { const i = x.c.findIndex(c => c[0].length > 1 && c[1] !== '-'); return i >= 0 ? i : x.c.findIndex(isV); };
  const tile = (c, q, plain) => q ? '<span class="tile q">?</span>' : `<button class="tile ${plain ? '' : c[1] === '-' ? 's' : isV(c) ? 'v' : ''}" data-s="${c[1]}">${c[0]}</button>`;
  const tiles = (x, q = -1) => `<div class="tiles">${x.c.map((c, i) => tile(c, i === q, x.k[0] === 'long')).join('')}</div>`;
  const pic = x => x.p ? `<span class="pic">${x.p}</span>` : '';
  // pictures that could be mistaken for each other never appear together
  const CLASH = ['hat cap','nap bed','pan pot dish can','bath tub','cut fix','sing song','home hut','kid man king','time date','run win','hug cute','note pen','red up','math ten six five nine','jet ship','dive wave','pine log tree leaf green','bed bedroom nap yawn','cake birthday date','home house','sing singing song music','swim swimming wave beach','fish fishing shark','rain raining','pan cooking food meat','clock time watch','boat ship','coat shirt dress scarf','book notebook note pen pencil math school','ball baseball','jet airplane pilot train','king queen','game toy','cash rich bank','world map','hot sun','cold snowman','kid man pilot nurse','dish fork spoon cup','bus car train','cap hat','light night moon','girl kid queen nurse'].map(x => x.split(' '));
  const clash = (a, b) => CLASH.some(g => g.includes(a) && g.includes(b));
  return { rnd, shuffle, ABC, words, isV, hole, tile, tiles, pic, clash };
})();
