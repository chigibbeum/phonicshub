"""Draws the scenery and team characters for the site's worlds into Website/worlds.
Run it only after changing a drawing here. The three pixel worlds (cave, dragon, city) need Chrome."""
import pathlib, random, subprocess, tempfile, sys

OUT = pathlib.Path(__file__).parent / 'Website' / 'worlds'
OUT.mkdir(exist_ok=True)
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
R = random.Random(7)

def P(d, fill, extra=''): return f'<path d="{d}" fill="{fill}" {extra}/>'
def L(d, stroke, w=5, extra=''): return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def C(x, y, r, fill, extra=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def E(x, y, rx, ry, fill, extra=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'
def B(x, y, w, h, fill, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'
def eye(x, y, r=7, c='#2a1a2e'): return E(x, y, r, r * 1.25, c) + C(x + r * .3, y - r * .45, r * .38, '#fff')
def smile(x, y, w=9, c='#2a1a2e'): return L(f'M{x-w} {y}q{w} {w*1.1} {w*2} 0', c, 4)

# ---------- characters, 120 x 110 ----------
CAST = {}
CAST['monster'] = [
  # Bud, a seed with leaf ears
  P('M58 34Q30 30 22 2q34 0 40 30z', '#4fae3c') + P('M62 34Q90 30 98 2 64 2 58 32z', '#6cc64c') + E(60, 68, 42, 38, '#b7e86e') + E(60, 82, 27, 21, '#f3fbd0')
  + E(38, 104, 14, 6, '#4fae3c') + E(82, 104, 14, 6, '#4fae3c') + eye(43, 62) + eye(77, 62) + smile(60, 74) + C(28, 74, 6, '#f7a35c') + C(92, 74, 6, '#f7a35c'),
  # Flick, a fox with a flame tail
  P('M92 100q26-10 20-42-6 8-10 6 2-18-10-30 0 22-12 34-10 18 12 32z', '#ffd23f') + P('M94 98q14-8 11-26-8 8-14 6-4 12 3 20z', '#ff6b35')
  + P('M20 46L16 4l32 20zM88 46l4-42-32 20z', '#e8622a') + P('M24 34l-2-18 14 10zM84 34l2-18-14 10z', '#ffd9b8') + P('M54 18q42 0 40 42-2 46-40 46T14 60q-2-42 40-42z', '#ff8c42')
  + P('M54 60q24-4 38 8-4 38-38 38T16 68q14-12 38-8z', '#fff0dc') + eye(38, 54) + eye(70, 54) + E(54, 70, 6, 4.5, '#2a1a2e') + smile(54, 80, 8),
  # Drip, a water pup with fins
  P('M60 26Q50 10 62-2 70 10 66 26z', '#2f9be0') + P('M22 54Q-2 44 4 22q22 4 28 20zM98 54q24-10 18-32-22 4-28 20z', '#2f9be0') + P('M60 20q42 0 42 46 0 42-42 42T18 66q0-46 42-46z', '#7fd3ff')
  + E(60, 78, 28, 23, '#effaff') + eye(42, 56, 8) + eye(78, 56, 8) + E(60, 68, 8, 5.5, '#1d4f80') + smile(60, 80, 10) + C(26, 72, 6, '#ff9db5') + C(94, 72, 6, '#ff9db5'),
  # Zap, a thunder bat
  P('M32 62Q8 28 0 48q4 4 2 14 8-2 10 8 8-2 10 8zM88 62q24-34 32-14-4 4-2 14-8-2-10 8-8-2-10 8z', '#6a45c2') + P('M34 34L28 4l26 20zM86 34l6-30-26 20z', '#8d64e8') + C(60, 62, 38, '#a884ff')
  + P('M66 62L46 86h12l-6 20 24-28H64z', '#ffd23f') + eye(44, 50) + eye(76, 50) + P('M50 62h20l-4 6-4-3-4 3-4-3z', '#2a1a2e') + E(46, 104, 9, 5, '#6a45c2') + E(78, 104, 9, 5, '#6a45c2'),
]
def hat(c, d): return P('M14 40q46-18 92 0-46 12-92 0z', d) + P('M30 36Q46 26 54-4 78-2 90 14 76 10 72 14q6 14 18 22-30-8-60 0z', c) + P('M32 34q28-10 56 0l-2-7q-26-8-51 0z', '#ffd36b')
CAST['wizard'] = [
  # Tom, a cat in a wizard hat
  P('M20 62l-4-26 24 12zM100 62l4-26-24 12z', '#4a4458') + P('M60 34q44 0 44 38 0 36-44 36T16 72q0-38 44-38z', '#615a75') + E(60, 86, 22, 16, '#cfc7dd')
  + ''.join(E(x, 64, 9, 10, '#ffe27a') + E(x, 64, 3.2, 8, '#221a2e') for x in (40, 80)) + P('M54 78h12l-6 7z', '#ff9db5') + smile(60, 88, 7) + L('M22 80l-16-3M22 88l-16 3M98 80l16-3M98 88l16 3', '#cfc7dd', 3) + hat('#7c1f3a', '#571329'),
  # Grub, a toad on a spell book
  B(10, 92, 100, 16, '#8a3b2a', 'rx="4"') + B(16, 95, 94, 9, '#fff1cf') + E(60, 70, 46, 28, '#8fbf4d') + C(36, 42, 16, '#8fbf4d') + C(84, 42, 16, '#8fbf4d')
  + ''.join(C(x, 40, 10, '#ffe9a8') + E(x, 41, 7, 3.6, '#221a2e') for x in (36, 84)) + L('M30 70q30 20 60 0', '#2f4a1c', 5) + C(24, 62, 4, '#6d9a35') + C(98, 64, 5, '#6d9a35') + C(60, 50, 4, '#6d9a35') + E(28, 94, 13, 6, '#6d9a35') + E(92, 94, 13, 6, '#6d9a35'),
  # Hoot, an owl with a letter
  P('M24 40L20 8l26 16zM96 40l4-32-26 16z', '#8a5a34') + P('M60 14q42 0 42 50 0 44-42 44T18 64q0-50 42-50z', '#a8713f') + E(60, 82, 27, 24, '#f2dcb3') + L('M46 74l5 5 5-5M64 74l5 5 5-5M55 86l5 5 5-5', '#c9a06a', 3)
  + C(41, 46, 19, '#fff4dc') + C(79, 46, 19, '#fff4dc') + C(43, 47, 10, '#221a2e') + C(77, 47, 10, '#221a2e') + C(46, 43, 3.6, '#fff') + C(80, 43, 3.6, '#fff') + P('M53 56h14l-7 13z', '#ffb02e')
  + B(38, 88, 44, 21, '#fffaf0', 'rx="2"') + L('M39 90l21 11 21-11', '#c9a06a', 2.5) + C(60, 101, 5, '#b3263e'),
  # Wisp, a friendly ghost with a scarf
  P('M60 8q38 0 38 46v46q-8 12-16 0-6 12-14 0-8 12-16 0-8 12-14 0-8 12-16 0V54Q22 8 60 8z', '#eef0ff') + P('M84 20q14 12 14 34v46q-6 8-12 4 6-50-2-84z', '#c9cdf0') + eye(46, 42, 8) + eye(74, 42, 8) + E(60, 58, 8, 7, '#2a1a2e')
  + ''.join(P(f'M{26+i*14} {70 + [0,3,5,3,0][i]}h14v13h-14z', '#b3263e' if i % 2 == 0 else '#ffc23d') for i in range(5)) + P('M78 80h16v24H78z', '#b3263e') + B(78, 88, 16, 8, '#ffc23d') + C(34, 54, 5, '#ffb3c6') + C(88, 54, 5, '#ffb3c6'),
]
def idol(back, front, skin, top, trim, extra=''):
    return back + P('M22 110q0-30 38-30t38 30z', top) + L('M44 84l16 14 16-14', trim, 5) + B(53, 70, 14, 14, skin) + E(60, 48, 29, 30, skin) + eye(48, 52, 5.5) + eye(72, 52, 5.5) + C(39, 62, 4.5, '#ff8fa8') + C(81, 62, 4.5, '#ff8fa8') + smile(60, 63, 7) + front + L('M31 50q-2 16 13 20', '#2a1a2e', 3) + C(45, 70, 3.6, '#2a1a2e') + extra
star = lambda x, y, s, c: f'<path transform="translate({x} {y}) scale({s})" d="M0-10l3 7 7 .6-5.4 4.6L6.500 10 0 6-6.500 10l1.900-7.800L-10-2.400-3-3z" fill="{c}"/>'
CAST['kpop'] = [
  # Dot, pink space buns
  idol(C(28, 18, 15, '#ff5fa8') + C(92, 18, 15, '#ff5fa8') + P('M24 74Q18 14 60 12t36 62z', '#ff5fa8'), P('M29 48q2-32 31-32t31 32q-10-16-16-18-20 10-34 6-8 4-12 12z', '#ff7dba'), '#f6cfae', '#fff', '#5b35c9', star(28, 18, .7, '#fff') + star(92, 18, .7, '#fff')),
  # Jax, blue swept hair
  idol(P('M28 50Q20 10 62 8q38 0 32 44z', '#2b6fe0'), P('M26 46Q24 6 66 6q34 2 28 42-6-14-12-18-22 8-42-2-6 8-14 18z', '#4f97ff'), '#eebd94', '#1f1b3a', '#ffd23f', C(91, 58, 3.500, '#ffd23f')),
  # Kit, long dark hair and a ribbon
  idol(P('M20 104Q14 12 60 12t40 92z', '#2c2140'), P('M29 50q0-34 31-34t31 34q-4-12-8-16H37q-6 6-8 16z', '#3d2e5c'), '#dba37b', '#19b5a5', '#fff', P('M88 20l-18-12v22zM88 20l18-12v22z', '#ffd23f') + C(88, 20, 5, '#ff9d1f')),
  # Pip, orange curls and shades
  idol(''.join(C(x, y, 14, '#e8622a') for x, y in ((30, 38), (34, 22), (50, 12), (68, 11), (84, 20), (91, 38))), ''.join(C(x, y, 9, '#ff8c42') for x, y in ((38, 26), (52, 20), (66, 20), (80, 26))), '#a86b45', '#ffd23f', '#d12f6f', B(36, 44, 21, 14, '#1f1b3a', 'rx="6"') + B(63, 44, 21, 14, '#1f1b3a', 'rx="6"') + L('M55 49h10', '#1f1b3a', 4) + L('M41 48l5 0M68 48l5 0', '#8fd8ff', 3)),
]
def villager(ears, head, muzzle, shirt, pat, nose, extra=''):
    return ears + P('M34 110q-2-34 26-34t26 34z', shirt) + pat + E(60, 46, 40, 35, head) + muzzle + eye(43, 44, 5.5) + eye(77, 44, 5.5) + nose + C(29, 56, 5.500, '#ff9d8a') + C(91, 56, 5.500, '#ff9d8a') + extra
CAST['island'] = [
  # Gus, a bear
  villager(C(28, 16, 14, '#8a5a34') + C(92, 16, 14, '#8a5a34') + C(28, 16, 7, '#d9a066') + C(92, 16, 7, '#d9a066'), '#a8713f', E(60, 60, 20, 14, '#f2dcb3'), '#2f9e8f', B(37, 94, 46, 6, '#fff3cf'), E(60, 53, 7, 5, '#3a2418') + smile(60, 62, 6, '#3a2418')),
  # Bun, a rabbit
  villager(E(42, 14, 10, 21, '#fbe3ea') + E(78, 14, 10, 21, '#fbe3ea') + E(42, 13, 5, 14, '#ff9db5') + E(78, 13, 5, 14, '#ff9db5'), '#fbe3ea', '', '#ffc93c', ''.join(C(x, y, 3.500, '#fff') for x, y in ((46, 94), (60, 100), (74, 94))), P('M55 54h10l-5 6z', '#e0607e') + smile(60, 62, 6)),
  # Peck, a duck
  villager(P('M54 16Q46 0 58-2q-2 8 6 6 6 2 2 14z', '#2f9e55'), '#4fbf73', '', '#fff3cf', L('M40 92h40M37 101h46', '#2b6fe0', 4), E(60, 60, 20, 9, '#ffb02e') + L('M43 60q17 6 34 0', '#c97a10', 3)),
  # Mitt, a cat
  villager(P('M24 34L22 0l28 14zM96 34l2-34-28 14z', '#5d6f8c') + P('M30 22l-1-12 11 6zM90 22l1-12-11 6z', '#ffc3cf'), '#7f93b3', E(60, 61, 17, 11, '#eef3fa'), '#e4572e', P('M60 92q-6-8-10-1 2 7 10 12 8-5 10-12-4-7-10 1z', '#fff3cf'), P('M55 53h10l-5 6z', '#ff8fa8') + smile(60, 61, 6) + L('M54 14v10M62 12v11M70 14v10', '#5d6f8c', 4)),
]
def put(world, i, x, y, h): return f'<svg x="{x}" y="{y}" width="{h*120/110:.0f}" height="{h}" viewBox="0 -8 120 118">{CAST[world][i]}</svg>'

# ---------- scenery, 1200 x 400. Land is drawn apart from the sky ----------
def grad(id, *stops): return f'<linearGradient id="{id}" x2="0" y2="1">' + ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + '</linearGradient>'
def cloud(x, y, s=1, c='#fff'): return P('M0 40q-10-26 20-26Q32-10 62 4q28-10 38 14 26 0 22 22z', c, f'transform="translate({x} {y}) scale({s})"')
def tuft(x, y, s, a, b): return f'<g transform="translate({x} {y}) scale({s})">' + P('M0 0Q-20-14-22-36-8-26-6-14-8-34 0-50 8-34 6-14 8-26 22-36 20-14 0 0z', a) + P('M0 0Q-8-12-6-30 0-20 0 0 0-20 6-30 8-12 0 0z', b) + '</g>'
def capsule(x, y, r): return f'<g transform="translate({x} {y}) rotate(-14) scale({r/50})">' + C(0, 0, 50, '#f4faff') + P('M-50 0a50 50 0 0 1 100 0z', '#1b8fe0') + P('M-38-20a42 42 0 0 1 30-22q4 6-4 9-12 4-18 15-4 4-8-2z', '#8fd6ff') + B(-50, -6, 100, 12, '#12304d') + C(0, 0, 50, 'none', 'stroke="#12304d" stroke-width="6"') + star(0, 0, 2.3, '#12304d') + star(0, 0, 1.6, '#ffd23f') + '</g>'
SCENES = {}

rays = ''.join(P(f'M600 270L{x} -40H{x+70}z', '#fff', 'opacity=".22"') for x in range(-700, 1900, 170))
grass = ''.join(tuft(x + R.randint(-8, 8), y + R.randint(-4, 4), s, a, b) for y, s, a, b, x0, x1 in ((318, .8, '#2f9e4f', '#5cc46a', 20, 420), (346, 1, '#23873f', '#46b558', 0, 460), (322, .8, '#2f9e4f', '#5cc46a', 800, 1190), (352, 1, '#23873f', '#46b558', 770, 1210)) for x in range(x0, x1, 30))
SCENES['monster'] = (grad('s', (0, '#1cb0f6'), (.45, '#8fe0fb'), (.7, '#fff3b8')), rays + cloud(90, 60, 1.2) + cloud(960, 40, 1.4) + cloud(700, 90, .7),
  P('M0 250q140-120 260-40 90-90 220 10 120-70 240 10 100-100 240-20 100-60 240 40v150H0z', '#5fb7d9') + P('M0 280q220-90 470-20t430-24 300 30v140H0z', '#8bd65f') + P('M0 300q300-50 640-6t560-14v130H0z', '#6cc64c')
  + P('M560 292q60 30-20 58t-60 50h260q0-30-60-54t-60-54z', '#f3dc9b') + put('monster', 1, 208, 214, 100) + put('monster', 3, 900, 196, 104) + grass + put('monster', 0, 440, 240, 86) + capsule(728, 318, 30))

def tower(x, w, top, base, roof, wall='#3b3564', lid='#262148'):
    s = B(x, top, w, base - top, wall) + B(x + w * .62, top, w * .38, base - top, '#2e2952') + P(f'M{x-7} {top}L{x+w/2} {top-roof}L{x+w+7} {top}z', lid)
    return s + ''.join(P(f'M{x+w*.3:.0f} {y+14}v-9q{w*.13:.0f}-10 {w*.26:.0f} 0v9z', '#ffd36b') for y in range(int(top) + 14, int(base) - 20, 38))
candle = lambda x, y, s=1: f'<g transform="translate({x} {y}) scale({s})">' + C(0, -8, 24, '#ffd36b', 'opacity=".22"') + B(-5, 4, 10, 30, '#fff1cf', 'rx="2"') + P('M0-20q12 14 0 22-12-8 0-22z', '#ffb02e') + P('M0-9q5 7 0 11-5-4 0-11z', '#fff6d0') + '</g>'
pine = lambda x, y, h, c: P(f'M{x} {y-h}l{h*.24:.0f} {h*.42:.0f}h-{h*.1:.0f}l{h*.2:.0f} {h*.58:.0f}h-{h*.68:.0f}l{h*.2:.0f}-{h*.58:.0f}h-{h*.1:.0f}z', c)
stars = lambda n, h, c='#fff': ''.join(C(R.randint(0, 1200), R.randint(5, h), R.choice((1.5, 2, 3)), c, f'opacity="{R.choice((.5,.8,1))}"') for _ in range(n))
SCENES['wizard'] = (grad('s', (0, '#141a46'), (.45, '#3d3a7e'), (.72, '#c9748a')), stars(60, 210) + C(930, 96, 70, '#ffe9b0', 'opacity=".2"') + C(930, 96, 48, '#ffefc4') + C(914, 84, 8, '#ead59c') + C(944, 110, 11, '#ead59c'),
  P('M0 270q200-80 420-20t420-10 360 10v150H0z', '#2c2a5e') + P('M400 300q40-60 120-62h200q110 4 160 62z', '#211d42')
  + tower(470, 44, 170, 262, 62) + tower(700, 50, 158, 262, 66) + B(500, 196, 220, 60, '#3b3564') + ''.join(B(500 + i * 24, 186, 13, 12, '#3b3564') for i in range(10)) + tower(520, 34, 130, 220, 56) + tower(575, 58, 96, 252, 84) + tower(652, 32, 138, 220, 50) + tower(760, 36, 196, 268, 48) + tower(436, 30, 210, 268, 42)
  + ''.join(P(f'M{x} 240v-16q8-12 16 0v16z', '#ffd36b') for x in (520, 548, 640, 668)) + P('M592 254v-24q12-18 24 0v24z', '#ffb84d')
  + B(0, 296, 1200, 104, '#35508a') + ''.join(B(R.randint(430, 800), y, R.randint(18, 60), 4, '#ffd36b', 'opacity=".6" rx="2"') for y in range(304, 372, 8)) + ''.join(B(R.randint(0, 1150), R.randint(304, 380), R.randint(30, 90), 3, '#7f9fd6', 'opacity=".5"') for _ in range(24))
  + ''.join(pine(x, 330 + R.randint(-8, 10), R.randint(90, 150), R.choice(('#14213f', '#1b2c4e'))) for x in [*range(-10, 330, 46), *range(900, 1230, 46)]) + P('M0 340q160-40 340 0t-60 60H0zM1200 336q-170-34-320 6t60 58h260z', '#101a33')
  + ''.join(candle(*a) for a in ((90, 110), (190, 60, .8), (290, 130, .9), (390, 70, .7), (820, 150, .7), (1040, 170, .8), (1130, 90)))
  + P('M846 60q18-14 30 4 12-18 32-6-18 2-24 18-6 6-14 0-6-16-24-16z', '#141a46'))

beam = lambda x, a, b, c: P(f'M{x} -10L{a} 300H{b}z', c, 'opacity=".28"')
heart = lambda x, y, s, c: P('M0 34C-46 2-36-36-14-34-4-33 0-22 0-20 0-22 4-33 14-34 36-36 46 2 0 34z', c, f'transform="translate({x} {y}) scale({s})"')
def stick(x, y, c, lean): return f'<g transform="translate({x} {y}) rotate({lean})">' + C(0, -30, 26, c, 'opacity=".3"') + B(-4, -16, 8, 40, '#fff', 'rx="3"') + C(0, -30, 14, c) + heart(0, -30, .22, '#fff') + '</g>'
crowd = ''
for x in range(-10, 1220, 52): crowd += stick(x + 26, 352 + R.randint(-10, 12), R.choice(('#ff6fb8', '#6fe3ff', '#ffe46b', '#c69bff')), R.randint(-18, 18))
for x in range(-10, 1220, 52): crowd += C(x, 392, 25, '#1c0c36') + B(x - 32, 396, 64, 20, '#1c0c36', 'rx="8"')
SCENES['kpop'] = (grad('s', (0, '#2b0f5c'), (.5, '#7a2bb8'), (.8, '#ff5fa8')), beam(120, 40, 330, '#ffe46b') + beam(330, 330, 620, '#6fe3ff') + beam(870, 580, 870, '#ff9bd0') + beam(1080, 870, 1160, '#ffe46b'),
  B(330, 66, 540, 196, '#180a33', 'rx="12"') + B(342, 78, 516, 172, '#41208a', 'rx="6"') + ''.join(B(356 + i * 24, 250 - h, 16, h, c, 'opacity=".9"') for i, (h, c) in enumerate((R.randint(24, 100), R.choice(('#ff6fb8', '#6fe3ff', '#ffe46b'))) for i in range(21))) + heart(600, 136, 1.35, '#fff') + heart(600, 135, 1.1, '#ff4f9e')
  + ''.join(B(x, 40, 16, 256, '#180a33') + ''.join(L(f'M{x+2} {y}l12 22', '#6b45b8', 3) for y in range(48, 280, 28)) for x in (270, 914)) + ''.join(C(x, 44, 13, '#fff3b8') for x in (278, 922)) + B(262, 30, 676, 14, '#180a33') + ''.join(C(x, 50, 9, '#fff3b8') for x in range(320, 900, 64))
  + ''.join(B(x, y, 62, 52, '#180a33', 'rx="6"') + C(x + 31, y + 26, 18, '#4a2f86') + C(x + 31, y + 26, 7, '#180a33') for x in (180, 958) for y in (190, 244)) + P('M130 296h940l60 60H70z', '#f7b6ff') + P('M70 356h1060v44H70z', '#5b2aa0') + ''.join(C(x, 368, 6, '#ffe46b') for x in range(96, 1120, 36))
  + ''.join(put('kpop', i, 384 + i * 112, 206, 102) for i in range(4)) + crowd)

def tree(x, y, s, fruit): return f'<g transform="translate({x} {y}) scale({s})">' + B(-9, -44, 18, 46, '#9a6238', 'rx="5"') + C(-30, -66, 32, '#3fa85a') + C(30, -66, 32, '#3fa85a') + C(0, -96, 38, '#4fbf6b') + C(0, -62, 30, '#4fbf6b') + ''.join(C(a, b, 9, fruit) + C(a - 3, b - 3, 2.5, '#fff') for a, b in ((-30, -62), (30, -62), (0, -96))) + '</g>'
flower = lambda x, y, c: L(f'M{x} {y}v14', '#2f8a48', 3) + ''.join(C(x + a, y + b, 4.5, c) for a, b in ((-5, 0), (5, 0), (0, -5), (0, 5))) + C(x, y, 3, '#fff3b8')
house = P('M0 110V40L70 0l70 40v70z', '#fff1d6') + P('M-16 48L70-10l86 58-10 14L70 14-6 62z', '#ef7d3b') + B(52, 60, 36, 50, '#2f9e8f', 'rx="16"') + C(80, 88, 3, '#ffd23f') + ''.join(B(x, 62, 26, 24, '#a9ecff', 'stroke="#c98a52" stroke-width="5" rx="4"') for x in (14, 102)) + B(100, -14, 18, 34, '#c98a52')
SCENES['island'] = (grad('s', (0, '#6fd6e8'), (.7, '#dcf8e8')), C(150, 74, 36, '#fff3b8') + cloud(300, 40, 1.1) + cloud(760, 66, .8) + cloud(1010, 30, 1.2),
  B(0, 214, 1200, 190, '#35b9c9') + ''.join(L(f'M{R.randint(0,1150)} {R.randint(224,262)}q10-7 20 0t20 0', '#b8f0ee', 4) for _ in range(20)) + P('M0 232q60-40 170-30t180 30zM1200 226q-60-30-150-24t-130 28z', '#4fbf6b')
  + P('M0 282q180-50 420-34t420-4 360 20v136H0z', '#7ed36a') + P('M0 318q240-34 560-12t640-14v108H0z', '#a5e27a') + P('M0 372q300-24 620-8t580-10v46H0z', '#f7e3ad')
  + tree(90, 296, 1.15, '#ff6b5e') + tree(330, 288, .95, '#ffb02e') + tree(1110, 298, 1.2, '#ff8fb0') + tree(720, 280, .8, '#ff6b5e') + f'<g transform="translate(860 178) scale(1.1)">{house}</g>' + f'<g transform="translate(180 192) scale(.8)">{house.replace("#ef7d3b", "#5b8fe0").replace("#2f9e8f", "#d9574a")}</g>'
  + P('M560 316q50 20 90 84h-130q40-40 40-84z', '#f3dc9b') + B(454, 288, 8, 40, '#9a6238') + B(428, 268, 60, 30, '#c98a52', 'rx="5"') + star(458, 283, 1, '#fff3cf') + put('island', 0, 590, 236, 92) + put('island', 1, 690, 252, 84) + put('island', 3, 356, 270, 76)
  + ''.join(flower(x, 344 + R.randint(-12, 14), R.choice(('#ff6b8a', '#fff', '#ffb02e', '#b28cff'))) for x in range(20, 1200, 58) if not 520 < x < 660)
  + C(520, 80, 26, '#ff6b5e') + L('M520 106v34', '#fff', 3) + B(506, 140, 28, 22, '#ffd23f') + B(517, 140, 6, 22, '#ff6b5e'))

# pixel worlds, after the look of Pick a Door
def crystal(x, y, h, w, lean, cs): return f'<g transform="translate({x} {y}) rotate({lean})">' + P(f'M{-w} 0L{-w} {-h*.72:.0f}L0 {-h}V0z', cs[0]) + P(f'M{w} 0V{-h*.72:.0f}L0 {-h}V0z', cs[1]) + P(f'M{-w*.35:.0f} 0V{-h*.7:.0f}L0 {-h}L{w*.3:.0f} {-h*.7:.0f}V0z', cs[2]) + '</g>'
GEM = (('#b06fd6', '#6a3a9c', '#e3bdf7'), ('#8a4fbd', '#4b2a78', '#c48fe8'), ('#cf96ee', '#8a4fbd', '#fbe9ff'))
rock = lambda pts, c: P('M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'z', c)
gems = ''.join(crystal(800 + 235 * a + R.randint(-14, 14), 196 + 150 * b + R.randint(-10, 10), R.randint(90, 170), R.randint(16, 28), l + R.randint(-10, 10), R.choice(GEM)) for a, b, l in ((-.9, .8, -30), (-1, .4, -62), (-.95, 0, -75), (-.8, -.4, -50), (-.5, -.7, -28), (0, -.75, 0), (.5, -.7, 28), (.8, -.4, 50), (.95, 0, 75), (1, .4, 62), (.9, .8, 30), (-.6, .75, -16), (.6, .75, 16), (-.7, .2, -40), (.7, .2, 40), (-.35, -.5, -16), (.35, -.5, 16)))
SCENES['cave'] = (grad('s', (0, '#10122e'), (.6, '#2b2f66'), (1, '#1d2350')), E(800, 210, 460, 260, '#7a4bb8', 'opacity=".45"') + ''.join(rock([(x, 0), (x + 40, R.randint(40, 130)), (x + 84, 0)], R.choice(('#1c2048', '#262a5c', '#6a3a9c'))) for x in range(-20, 1200, 74)),
  rock([(0, 400), (0, 90), (70, 150), (120, 210), (230, 236), (330, 290), (420, 400)], '#1c2048') + rock([(0, 400), (0, 190), (110, 250), (260, 300), (330, 400)], '#262a5c') + rock([(1200, 60), (1110, 130), (1080, 250), (1010, 310), (1200, 400)], '#262a5c')
  + gems + P('M716 296V180q8-66 84-104 76 38 84 104v116z', '#5b2f8c') + P('M734 296V186q8-52 66-86 58 34 66 86v110z', '#cfa3f0') + ''.join(B(x, 130, 4, 166, '#a874d6') for x in (766, 800, 834)) + B(734, 172, 44, 9, '#e8a23c') + B(734, 254, 44, 9, '#e8a23c') + star(846, 222, 1.5, '#ffd36b') + P('M690 296h220l24 18H666z', '#ffe9c9')
  + B(0, 312, 1200, 90, '#1f7f92') + ''.join(B(R.randint(560, 1010), R.randint(318, 386), R.randint(24, 80), 5, R.choice(('#b78be6', '#e3bdf7', '#4fc3c7'))) for _ in range(40)) + ''.join(B(R.randint(0, 1150), R.randint(318, 390), R.randint(24, 90), 4, R.choice(('#2fa3ad', '#155a74'))) for _ in range(50))
  + crystal(500, 330, 100, 20, -8, GEM[0]) + crystal(535, 330, 66, 15, 14, GEM[2]) + crystal(180, 340, 76, 16, -10, GEM[1]) + crystal(210, 340, 50, 12, 16, GEM[0]) + rock([(0, 400), (30, 366), (150, 356), (240, 378), (290, 400)], '#10122e') + rock([(1200, 400), (1180, 352), (1060, 362), (960, 400)], '#10122e'))
dragon = P('M0 0q60-40 120-14 40 16 76-6l34-26 40-6 26 12-14 12-26 2-22 24q-46 40-108 26-60-14-126 26-40 20-96 8 60-6 96-58z', '#7c2242') + P('M96-8Q60-110-60-120q34 20 30 44 24-6 36 14 22-8 30 16 24-4 60 38z', '#b5384f') + P('M140-4Q170-110 270-130q-22 26-14 48-26-2-30 20-24-4-26 18-26 0-60 40z', '#94294a') + L('M96-8Q60-90-60-120M140-4Q170-100 270-130', '#4c1433', 7) + P('M262-50l-12-22 24 14zM284-48l2-24 10 20z', '#ffd36b') + C(282, -40, 4, '#ffe46b')
SCENES['dragon'] = (grad('s', (0, '#3a1c63'), (.35, '#8c3a86'), (.6, '#f0745c'), (.78, '#ffd27a')), C(420, 236, 60, '#fff0b0') + ''.join(B(R.randint(0, 1100), R.randint(20, 200), R.randint(60, 190), R.choice((7, 11)), R.choice(('#b5508f', '#f59a7a', '#6e2f80')), 'rx="5" opacity=".75"') for _ in range(26)),
  rock([(0, 400), (0, 230), (90, 170), (170, 236), (260, 190), (380, 268), (520, 214), (650, 272), (800, 200), (930, 262), (1060, 180), (1200, 250), (1200, 400)], '#7a3470') + rock([(0, 400), (0, 290), (160, 254), (330, 300), (560, 272), (800, 304), (1000, 258), (1200, 290), (1200, 400)], '#4d2258')
  + ''.join(tower(x, w, t, 300, r, '#371a47', '#230f33') for x, w, t, r in ((930, 40, 200, 44), (1090, 44, 190, 50), (990, 60, 156, 66))) + B(950, 236, 160, 64, '#371a47') + P('M0 330q200-40 420-10t400-6 380-4v90H0z', '#271036') + ''.join(P(f'M{x} {y}q-18-20 0-46 4 14 12 16 8 18-12 30z', '#ff9d2e') + P(f'M{x} {y}q-7-9 1-22 10 12-1 22z', '#ffe46b') for x, y in ((150, 340), (300, 326), (640, 332), (880, 324), (1150, 330)))
  + ''.join(pine(x, 352 + R.randint(-6, 14), R.randint(50, 96), '#1a0a28') for x in range(0, 1230, 58)) + f'<g transform="translate(520 176) scale(1.05)">{dragon}</g>')
def block(x, w, h, c):
    return B(x, 268 - h, w, h, c) + ''.join(B(a, b, 5, 6, R.choice(('#ffd36b', '#ffe9a8', '#8fd8ff'))) for a in range(x + 6, x + w - 6, 12) for b in range(268 - h + 8, 258, 13) if R.random() < .42)
SCENES['city'] = (grad('s', (0, '#11143a'), (.5, '#33387e'), (.7, '#8a5a9c')), stars(50, 150) + ''.join(B(R.randint(0, 1100), R.randint(40, 170), R.randint(80, 220), R.choice((8, 12)), R.choice(('#2a2f6c', '#4a4a92')), 'rx="5" opacity=".7"') for _ in range(18)) + C(250, 80, 28, '#ffefc4'),
  P('M0 250q160-60 330-20t380-20 490 10v60H0z', '#232a5e') + ''.join(block(x, R.randint(34, 56), R.randint(40, 100), '#2b2f66') for x in range(0, 1200, 50)) + ''.join(block(x, R.randint(30, 60), R.randint(26, 70), '#1d2150') for x in range(-10, 1200, 58))
  + P('M822 268L848 60 860 20 872 60 898 268z', '#5b66b0') + P('M860 268V20l12 40 26 208z', '#ffc56b') + ''.join(B(860 - t, y, 2 * t, 3, '#ffe9a8') for y in range(76, 262, 14) for t in [round(9 + (y - 60) / 8.5)]) + B(858, 4, 4, 28, '#ffe9a8')
  + B(0, 268, 1200, 134, '#1b2a5e') + ''.join(B(R.randint(0, 1180), y, R.randint(10, 46), 4, R.choice(('#ffd36b', '#4fc3c7', '#7f8fe0', '#ff9d6b')), 'opacity=".8"') for y in range(276, 392, 5) for _ in range(5)) + ''.join(B(846 + R.randint(-20, 24), y, 34, 4, '#ffc56b') for y in range(272, 380, 9))
  + P('M0 322h1200v12H0z', '#3d4488') + ''.join(P(f'M{x} 334h26v66h-26z', '#2b2f66') + L(f'M{x+13} 334q70 50 148 0', '#3d4488', 7) for x in range(-60, 1200, 148)) + ''.join(B(x, 300, 4, 22, '#3d4488') + C(x + 2, 299, 5, '#ffe9a8') for x in range(20, 1200, 60)) + ''.join(B(x, 304, 78, 18, '#e8ecff', 'rx="4"') + ''.join(B(x + 8 + i * 17, 308, 11, 8, '#ffc56b') for i in range(4)) for x in range(330, 670, 82)))

def svg(defs, body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400"><defs>{defs}</defs>{body}</svg>'

DITHER = '''<!DOCTYPE html><meta charset="utf-8"><style>*{margin:0}body{overflow:hidden}canvas{display:block}</style><canvas id="c" width="400" height="134"></canvas><script>
const i=new Image();i.onload=()=>{const c=document.getElementById('c'),x=c.getContext('2d');x.drawImage(i,0,0,400,134);const d=x.getImageData(0,0,400,134),p=d.data,M=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
for(let y=0;y<134;y++)for(let a=0;a<400;a++){const k=(y*400+a)*4,t=(M[(y%4)*4+a%4]/16-.47)*22;for(let j=0;j<3;j++)p[k+j]=Math.max(0,Math.min(255,Math.round((p[k+j]+t)/23)*23));p[k+3]=p[k+3]>127?255:0}x.putImageData(d,0,0)};
i.src='data:image/svg+xml,'+encodeURIComponent(document.getElementById('s').textContent)</script>'''
def pixel(name, text):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        page = pathlib.Path(t) / 'p.html'
        page.write_text(DITHER.replace('<script>', f'<script type="text/plain" id="s">{text}</script><script>', 1), encoding='utf8')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=400,134', '--default-background-color=00000000', '--virtual-time-budget=3000', f'--user-data-dir={t}/u', f'--screenshot={OUT / name}', page.as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

for w, (sky, air, land) in SCENES.items():
    full, only = svg(sky, B(0, 0, 1200, 400, 'url(#s)') + air + land), svg('', land)
    if w in ('cave', 'dragon', 'city'): pixel(f'{w}.png', full); pixel(f'{w}-land.png', only)
    else: (OUT / f'{w}.svg').write_text(full, encoding='utf8'); (OUT / f'{w}-land.svg').write_text(only, encoding='utf8')
for w, cast in CAST.items():
    for i, c in enumerate(cast): (OUT / f'{w}-{i+1}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="236" viewBox="0 -8 120 118">{c}</svg>', encoding='utf8')
print('Saved', len(list(OUT.iterdir())), 'pictures in', OUT)
