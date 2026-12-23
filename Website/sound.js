// Shared by every game: teacher recordings, computer voice, small effects.
window.Sound = (() => {
  // key, letters, example word
  const SOUNDS = [['s','s','sun'],['a','a','cat'],['t','t','ten'],['p','p','pen'],['i','i','pig'],['n','n','net'],['m','m','map'],['d','d','dog'],['g','g','get'],['o','o','hot'],['k','c, k, ck','cat, kid, duck'],['e','e','bed'],['u','u','cup'],['r','r','run'],['h','h','hat'],['b','b','bat'],['f','f','fan'],['l','l','leg'],['j','j','jam'],['v','v','vet'],['w','w, wh','win, when'],['x','x','box'],['y','y','yes'],['z','z','zip'],['sh','sh','ship'],['ch','ch','chin'],['th','th','thin'],['dh','th','this'],['ng','ng','king'],['kw','qu','queen'],['ay','a_e, ai, ay','cake, rain, day'],['ee','ee, ea','tree, leaf'],['eye','i_e, igh, y','bike, night, my'],['oh','o_e, oa, ow','bone, boat, show'],['yoo','u_e','cube'],['oo','oo, ue, ew','moon, blue, new'],['uu','oo','book'],['ar','ar','car'],['or','or, ore','fork, store'],['er','er, ir, ur','her, bird, turn'],['ow','ou, ow','house, cow'],['oy','oi, oy','join, boy'],['aw','aw, al','saw, ball'],['air','air, ear','chair, bear'],['ear','ear','year']];
  const VOWELS = 'a e i o u ay ee eye oh yoo oo uu ar or er ow oy aw air ear'.split(' ');
  const rec = { ...(window.VOICE || {}) };
  let db = null, audio = null, ctx = null;
  const store = mode => db.transaction('voice', mode).objectStore('voice');
  const ready = new Promise(done => {
    try {
      const q = indexedDB.open('phonics-voice', 1);
      q.onupgradeneeded = () => q.result.createObjectStore('voice');
      q.onerror = () => done();
      q.onsuccess = () => {
        db = q.result;
        const c = store('readonly').openCursor();
        c.onsuccess = () => { const r = c.result; if (r) { rec[r.key] = r.value; r.continue(); } else done(); };
        c.onerror = () => done();
      };
    } catch { done(); }
  });
  function save(key, url) {
    if (url) rec[key] = url; else delete rec[key];
    try { url ? store('readwrite').put(url, key) : store('readwrite').delete(key); } catch {}
  }
  function stop() { if (audio) { audio.pause(); audio = null; } try { speechSynthesis.cancel(); } catch {} }
  function play(key) {
    if (!rec[key]) return false;
    stop(); audio = new Audio(rec[key]); audio.play().catch(() => {}); return true;
  }
  function speak(word) {
    if (!hasVoice()) return false; // never read English with, say, a Korean voice
    stop();
    const u = new SpeechSynthesisUtterance(word), v = speechSynthesis.getVoices();
    u.lang = 'en-US'; u.rate = .8;
    u.voice = v.find(x => x.lang === 'en-US' && /natural|google/i.test(x.name)) || v.find(x => /^en[-_]US/.test(x.lang)) || v.find(x => /^en/i.test(x.lang));
    speechSynthesis.speak(u); return true;
  }
  const hasVoice = () => 'speechSynthesis' in window && speechSynthesis.getVoices().some(v => /^en/i.test(v.lang));
  const onVoices = f => { if ('speechSynthesis' in window) speechSynthesis.addEventListener?.('voiceschanged', f); };
  // mode: teacher (silent), mine (recordings, computer for unrecorded words), computer (whole words only)
  const word = (w, mode) => mode !== 'teacher' && ((mode === 'mine' && play('word:' + w)) || speak(w));
  const canSay = (w, mode) => mode !== 'teacher' && ((mode === 'mine' && !!rec['word:' + w]) || hasVoice());
  const sound = (k, mode) => mode === 'mine' && play('sound:' + k);
  function tone(freqs, len = .12, type = 'triangle', vol = .12) {
    try {
      ctx = ctx || new AudioContext(); ctx.resume();
      freqs.forEach((f, i) => {
        const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime + i * len;
        o.type = type; o.frequency.value = f; g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + len * 1.6);
        o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + len * 1.7);
      });
    } catch {}
  }
  const fx = { tap: () => tone([330], .07), join: () => tone([392, 392], .16, 'square', .04), good: () => tone([523, 659, 784], .11), bad: () => tone([220, 196], .14) };
  let recorder = null;
  async function record(key) {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    return new Promise((ok, no) => {
      const bits = []; recorder = new MediaRecorder(stream);
      const timer = setTimeout(stopRecord, 4000);
      recorder.ondataavailable = e => bits.push(e.data);
      recorder.onstop = () => {
        clearTimeout(timer); stream.getTracks().forEach(t => t.stop());
        const f = new FileReader(), b = new Blob(bits, { type: recorder.mimeType }); recorder = null;
        f.onload = () => { save(key, f.result); ok(); }; f.onerror = no; f.readAsDataURL(b);
      };
      recorder.start();
    });
  }
  function stopRecord() { if (recorder && recorder.state === 'recording') recorder.stop(); }
  return { canSay, hasVoice, onVoices, SOUNDS, VOWELS, rec, ready, save, stop, play, word, sound, fx, record, stopRecord, exportFile: () => 'window.VOICE=' + JSON.stringify(rec) + ';\n' };
})();
