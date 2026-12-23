"""Turns "Phonics Word List.csv" into Website/words.js, the word data every game reads.
Run again after editing the CSV:  python make-words.py"""
import csv, json, os, re
here = os.path.dirname(os.path.abspath(__file__))
PIC = dict(p.split("=") for p in """nap=😴 pan=🍳 pin=📌 tap=🚰 cat=🐱 map=🗺️ man=👨 kid=🧒 pot=🍲 dog=🐶 can=🥫 cap=🧢 bat=🦇 hat=🎩
bed=🛏️ red=🔴 pen=🖊️ ten=🔟 net=🥅 hot=🥵 hug=🤗 bug=🐛 cup=☕ sun=☀️ run=🏃 nut=🥜 cut=✂️ hut=🛖 tub=🛁 up=⬆️ ram=🐏 jet=✈️ leg=🦵
log=🪵 win=🏆 fox=🦊 box=📦 six=6️⃣ fix=🔧 ship=🚢 shop=🏪 fish=🐟 dish=🍽️ cash=💵 rich=🤑 math=➗ bath=🛀 duck=🦆 sock=🧦 king=🤴 ring=💍
sing=🎤 song=🎵 cake=🎂 date=📅 wave=🌊 game=🎮 ape=🦍 bike=🚲 kite=🪁 five=5️⃣ nine=9️⃣ time=⏰ lime=🍋‍🟩 pine=🌲 dive=🤿 hole=🕳️ home=🏠
bone=🦴 cone=🍦 rose=🌹 nose=👃 note=📝 vote=🗳️ cube=🧊 mute=🔇 cute=🥰""".split())
del PIC["lime"]  # too new: shows as an empty box on older tablets
Z = {"use", "fuse", "rose", "hose", "nose"}          # s says /z/
YOO = {"cube", "huge", "mule", "fume", "use", "fuse", "cute", "mute"}
BUZZ = {"this", "that", "then", "them"}
SAME = {"c": "k", "ck": "k", "wh": "w"}
def cars(w):
    parts = re.findall("sh|ch|th|wh|ck|ng|.", w)
    magic = len(parts) > 2 and parts[-1] == "e" and parts[-2] not in "aeiou"
    out = []
    for i, g in enumerate(parts):
        l = g.lower(); s = SAME.get(l, l)
        if magic and i == len(parts) - 1: s = "-"
        elif magic and i == len(parts) - 3: s = {"a": "ay", "i": "eye", "o": "oh", "u": "yoo" if w in YOO else "oo"}[l]
        elif l == "s" and w in Z: s = "z"
        elif l == "g" and w == "huge": s = "j"
        elif l == "th" and w in BUZZ: s = "dh"
        out.append([g, s])
    return out
rows = []
for r in csv.DictReader(open(os.path.join(here, "Phonics Word List.csv"), encoding="utf-8-sig")):
    w, st = r["Word"].strip(), r["Stage"][0]
    if st == "2": sk = ["s" + r["Unlocks at"][-1], "short-" + r["Vowel"][-1]]
    elif st == "3": sk = [{"th (quiet: thin)": "th", "th (buzzing: this)": "dh"}.get(r["Family or sound"], r["Family or sound"])]
    else: sk = ["long-" + r["Vowel"][-1]]
    rows.append(dict(w=w, k=sk, c=cars(w), **({"p": PIC[w]} if w in PIC else {})))
missing = set(PIC) - {r["w"] for r in rows}
with open(os.path.join(here, "Website", "words.js"), "w", encoding="utf-8") as f:
    f.write("// Made by make-words.py from Phonics Word List.csv. Edit the CSV, not this file.\n"
            "// w word, k skills, c cars [letters, sound], p picture\nwindow.WORDS=[\n"
            + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n];\n")
print(len(rows), "words,", sum("p" in r for r in rows), "with pictures; pictures not in list:", missing)
