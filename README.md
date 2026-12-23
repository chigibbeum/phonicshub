# Phonics games
- Open `Website\index.html` in Chrome or Edge and pick a game. Every game lets you choose words by **camp lesson** or by **phonics skill**.
  - `word-train.html` Word Train: join the sounds, read the word (one student or the class; also where voices are recorded).
  - `class-escape.html` Class Escape: whole class, 24 doors, sled away from the snowball; read, spell or missing sound, teacher judges. Lesson 1 = letters.
  - `team-doors.html` Team Doors: 2-4 monster teams take turns, traps and treasure, most hearts wins; Undo takes back the last answer.
  - `tower-builder.html` Tower Builder: whole class adds floors to a tower; each class's tower, known/missed words and building days are saved in the browser (localStorage `phonics-classes`), with a copy/paste code to move them to another computer.
  - `frog-hop.html` Frog Hop: one student or the class; hop on moving logs to spell a word, follow ABC order, or sort vowels and consonants. Checks answers itself. A wrong log sinks and the frog stays on its row. Arrow keys and space, or tap.
  - `rocket-blast.html` Rocket Blast: one student; blast the meteor with the right letter, first sound, missing sound or word. Calm speed = meteors wait. Checks answers itself; missed ones come back.
  - `snake.html` Snake: one student or the class; move through a maze and eat the letters to spell the word in the middle, follow ABC order, or find vowels or consonants. Eats only on space (or a tap). Checks answers itself; a letter needed later stays, a wrong one disappears.
  - `story-hunt.html` Story Hunt: one student or the class; six old tales in short sentences, tap every word that fits. Look = spelling (any word with the letters), Listen = phonics (only words with the sound: *have* is a trap for *a_e*). Stories, pictures and the sounds of every story word are in `stories.js` (how to edit is at the top of that file). It lists the camp lessons itself, so it does not use `picker.js`.
- Words come from `Phonics Vocabulary.csv`; `Camp Lessons.csv` says which skills belong to which of the 20 lessons. After editing either one, run `python make-words.py` (rewrites `Website\words.js` and the Lesson column; pictures and longer words are set in that script).
- Shared by all games: `Website\sound.js` (voices, recordings, effects), `words.js` (words + lessons), `picker.js` (lesson/skill choice), `bits.js` (letters, sound tiles, small helpers). Door games also share `doors.js` (doors, questions, Got it / Missed it, undo), `monsters.js` (Blip, Zug, Fizz, Nub) and `game.css`. Frog Hop and Snake share `solo.js` (setup choices, fair wrong letters, the sign, end lists) and `solo.css`. `voice.js` holds exported recordings.
- **Worlds:** the home page has a "Choose a world" row that dresses every game (Monster Field, Wizard School, K-Pop Stage, Island Village, Crystal Cave, Dragon Sunset, Night City, or each game's own look). The choice is remembered in the browser.
  - `themes.js` = the list, title fonts and team characters; `themes.css` = colors and scenery; `worlds\` = pictures, drawn by `python make-worlds.py` (original art; needs Chrome for the pixel worlds).
  - A new game page needs `<script src="themes.js"></script>` right after `<meta charset>`, the usual color names (`--ink --snow --red --blue`...) and `.scene`, `.hall`, `.sky`, `.river` or `.space` for its scenery. Vowels stay red and consonants blue in every world.
- `Phonics Skill List.csv` is the full skill list. `Phonics Word List.csv` is the old Word Train list; nothing reads it now.
- The full phonics plan and the 20 camp lessons: https://claude.ai/artifact/HjMXHDfurMG6U3imWNpL8e

## Live site

https://phonics.gibbeumful.com (Vercel project `phonicshub`). Every push to `main` updates it. `vercel.json` publishes only the `Website` folder.
