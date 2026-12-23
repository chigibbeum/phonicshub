"""Builds Website/words.js (the words every game reads) from "Phonics Vocabulary.csv",
and fills in that file's Lesson column. Run again after editing the CSV:  python make-words.py"""
import csv, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
VOC = os.path.join(here, "Phonics Vocabulary.csv")
# which skills belong to which camp lesson: edit Camp Lessons.csv to change this
LESSONS = list(csv.DictReader(open(os.path.join(here, "Camp Lessons.csv"), encoding="utf-8-sig")))
OF = {k: int(l["Lesson"]) for l in LESSONS for k in l["Skill numbers"].split() if k != "all"}
# lesson 18: longer words, one part on each car
PARTS = """rab-bit lem-on kit-chen win-ter les-son but-ton pen-cil ro-bot mu-sic ti-ger pa-per pi-lot bed-room class-room bath-room birth-day base-ball
air-plane note-book home-work in-side snow-man sun-day cook-ing fish-ing sing-ing swim-ming rain-ing jump-ing""".split()
PIC = dict(p.split("=") for p in """nap=😴 pan=🍳 pin=📌 tap=🚰 cat=🐱 map=🗺️ man=👨 kid=🧒 pot=🍲 dog=🐶 can=🥫 cap=🧢 bat=🦇 hat=🎩
bed=🛏️ red=🔴 pen=🖊️ ten=🔟 net=🥅 hot=🥵 hug=🤗 bug=🐛 cup=☕ sun=☀️ run=🏃 nut=🥜 cut=✂️ hut=🛖 tub=🛁 up=⬆️ ram=🐏 jet=✈️ leg=🦵
log=🪵 win=🏆 fox=🦊 box=📦 six=6️⃣ fix=🔧 ship=🚢 shop=🏪 fish=🐟 dish=🍽️ cash=💵 rich=🤑 math=➗ bath=🛀 duck=🦆 sock=🧦 king=🤴 ring=💍
sing=🎤 song=🎵 cake=🎂 date=📅 wave=🌊 game=🎮 ape=🦍 bike=🚲 kite=🪁 five=5️⃣ nine=9️⃣ time=⏰ pine=🌲 dive=🤿 hole=🕳️ home=🏠
bone=🦴 cone=🍦 rose=🌹 nose=👃 note=📝 vote=🗳️ cube=🧊 mute=🔇 cute=🥰 pig=🐷 bus=🚌 egg=🥚 bank=🏦 drum=🥁 dress=👗 clock=🕐 sled=🛷
black=⚫ stop=🛑 swim=🏊 milk=🥛 hand=✋ tent=⛺ film=🎬 lunch=🍱 wind=💨 strong=💪 grape=🍇 white=⚪ tree=🌳 green=🟢 cheese=🧀 meat=🥩 leaf=🍃
beach=🏖️ queen=👸 three=3️⃣ train=🚆 rain=🌧️ boat=⛵ coat=🧥 pie=🥧 night=🌃 light=💡 cold=🥶 food=🍔 tooth=🦷 spoon=🥄 school=🏫 book=📖 good=👍
blue=🔵 fruit=🍎 car=🚗 star=⭐ shark=🦈 scarf=🧣 card=🃏 fork=🍴 door=🚪 corn=🌽 four=4️⃣ bird=🐦 shirt=👕 nurse=👩‍⚕️ house=🏠 cow=🐄 moon=🌙 girl=👧 toy=🧸
ball=⚽ yawn=🥱 wall=🧱 walk=🚶 talk=🗣️ bear=🐻 chair=🪑 watch=⌚ world=🌍 rabbit=🐰 lemon=🍋 pencil=✏️ robot=🤖 music=🎵 tiger=🐯 pilot=👨‍✈️
bedroom=🛏️ birthday=🎂 baseball=⚾ airplane=✈️ notebook=📓 snowman=⛄ cooking=🍳 fishing=🎣 singing=🎤 swimming=🏊 raining=🌧️""".split())
Z = set("use fuse rose hose nose those these close cheese please choose".split())
YOO = set("cube huge mule fume use fuse cute mute".split())
BUZZ = set("this that then them than these those".split())
SAME = {"c": "k", "ck": "k", "wh": "w", "tch": "ch", "ll": "l", "ss": "s", "ff": "f", "gg": "g", "qu": "kw", "ve": "v"}
TEAM = {"3.7": {"n": "ng"}, "6.2": {"ee": "ee", "ea": "ee", "ie": "ee"}, "6.3": {"ai": "ay", "ay": "ay"}, "6.4": {"oa": "oh", "ow": "oh"}, "6.5": {"igh": "eye", "ie": "eye"},
        "6.6": {"y": "eye"}, "6.7": {"oo": "oo"}, "6.8": {"oo": "uu"}, "6.9": {"ue": "oo", "ew": "oo", "ui": "oo"}, "6.10": {"o": "oh", "i": "eye"},
        "7.1": {"ar": "ar"}, "7.2": {"ore": "or", "oor": "or", "our": "or", "oar": "or", "or": "or"}, "7.3": {"ear": "er", "er": "er", "ir": "er", "ur": "er"},
        "7.4": {"ou": "ow", "ow": "ow"}, "7.5": {"oi": "oy", "oy": "oy"}, "7.6": {"aw": "aw", "al": "aw", "a": "aw"}, "7.7": {"air": "air", "are": "air", "ear": "air"},
        "7.8": {"ear": "ear", "ere": "ear"}, "7.9": {}}
# words the rules cannot split
ODD = {"school": "s/s ch/k oo/oo l/l", "sour": "s/s ou/ow r/r", "voice": "v/v oi/oy ce/s", "want": "w/w a/o n/n t/t", "wash": "w/w a/o sh/sh",
       "watch": "w/w a/o tch/ch", "warm": "w/w ar/or m/m", "word": "w/w or/er d/d", "work": "w/w or/er k/k", "world": "w/w or/er l/l d/d", "why": "wh/w y/eye",
       "news": "n/n ew/oo s/z", "ski": "s/s k/k i/ee", "all": "a/aw ll/l", "sixth": "s/s i/i x/x th/th", "think": "th/th i/i n/ng k/k", "pink": "p/p i/i n/ng k/k",
       "thank": "th/th a/a n/ng k/k", "bank": "b/b a/a n/ng k/k", "both": "b/b o/oh th/th"}
OPEN = {"be": "ee", "he": "ee", "me": "ee", "we": "ee", "she": "ee", "go": "oh", "no": "oh", "so": "oh", "hi": "eye"}
def cars(w, k):
    if w in ODD: return [x.split("/") for x in ODD[w].split()]
    low = w.lower()
    if w in OPEN: return [[low[:-1], low[:-1]], [low[-1], OPEN[w]]]
    team = {} if k == "3.7" else TEAM.get(k, {})
    gs = sorted(list(team) + "tch wh sh ch th ck ng qu ll ss ff gg".split(), key=len, reverse=True)
    p, i = [], 0
    while i < len(w):
        g = next((g for g in gs if low.startswith(g, i)), low[i]); p.append(w[i:i + len(g)]); i += len(g)
    magic = k[0] == "5"
    if not magic and len(p) > 2 and p[-1] == "e" and p[-2] in "sv": p[-2:] = [p[-2] + "e"]
    out = []
    for j, g in enumerate(p):
        l = g.lower(); s = team.get(l) or SAME.get(l, l)
        if magic and j == len(p) - 1: s = "-"
        elif magic and j == len(p) - 3: s = {"a": "ay", "e": "ee", "i": "eye", "o": "oh", "u": "yoo" if w in YOO else "oo"}[l]
        elif l in ("s", "se"): s = "z" if w in Z and j else "s"
        elif l == "g" and w == "huge": s = "j"
        elif l == "th" and w in BUZZ: s = "dh"
        out.append([g, s])
    return out
LONG = set("angry baby candy city curly family fifty happy hungry july monkey pretty ready really runny salty sleepy sorry story study sunny tasty turkey twenty very windy worry party thirty early thirsty forty cloudy flower tower cookie crayon yellow august water".split())
rows = list(csv.DictReader(open(VOC, encoding="utf-8-sig")))
if "Lesson" not in rows[0]:
    for r in rows: r["Lesson"] = ""
parts = {p.replace("-", ""): p.split("-") for p in PARTS}
out, seen = [], set()
sets = {c: i + 1 for i, s in enumerate(["satpin", "mdgock", "eurhb", "fljvw", "xyzq"]) for c in s}
for r in rows:
    w, k = r["Word"], r["Skill no."]; one = k[0] in "234567" and w.lower() not in LONG
    n = 18 if w.lower() in parts else OF.get(k, "") if one else ""
    r["Lesson"] = n
    if w.lower() in parts: # keep capitals: Sun-day
        c, i, sk = [], 0, ["long"]
        for x in parts[w.lower()]: c.append([w[i:i + len(x)], ""]); i += len(x)
    elif one and len(w) > 1:
        c, sk = cars(w, k), [k]
        if k[0] == "2": sk.append("s%d" % max(sets[x] for x in w.lower()))
    else: continue
    seen.add(w.lower()); out.append(dict(w=w, k=sk, l=n or 0, c=c, **({"p": PIC[w.lower()]} if w.lower() in PIC else {})))
for w, p in parts.items():
    if w not in seen: out.append(dict(w=w, k=["long"], l=18, c=[[x, ""] for x in p], **({"p": PIC[w]} if w in PIC else {})))
assert all("".join(g for g, _ in x["c"]) == x["w"] for x in out)
with open(VOC, "w", newline="", encoding="utf-8-sig") as f:
    d = csv.DictWriter(f, rows[0].keys()); d.writeheader(); d.writerows(rows)
with open(os.path.join(here, "Website", "words.js"), "w", encoding="utf-8") as f:
    f.write("// Made by make-words.py from Phonics Vocabulary.csv. Edit the CSV, not this file.\n"
            "// w word, k skills, l camp lesson (0 = none), c cars [letters, sound], p picture\nwindow.WORDS=[\n"
            + ",\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n];\n// camp lessons: n number, d day, t title, all = every lesson word\nwindow.LESSONS=" + json.dumps([dict(n=int(l["Lesson"]), d=int(l["Day"]), t=l["Title"], all=l["Skill numbers"] == "all") for l in LESSONS], ensure_ascii=False) + ";\n")
if __name__ == "__main__":
    from collections import Counter
    print(len(out), "words,", sum("p" in x for x in out), "with pictures")
    print("per lesson", sorted(Counter(x["l"] for x in out).items()))
    print("pictures with no word:", set(PIC) - {x["w"].lower() for x in out})
