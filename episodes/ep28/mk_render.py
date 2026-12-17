import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CL = json.load(open('clips.json')); OV = json.load(open('overlays.json'))
R = json.load(open(f'{HERE}/render.json'))
def blk_start(b): return next(c['final_start'] for c in CL if c['block'] == b)
def to_final(b, m):
    for c in CL:
        if c['block'] == b and 'm0' in c and c['m0'] - 0.01 <= m <= c['m1'] + 0.01:
            return c['final_start'] + (m - c['m0'])
    raise SystemExit(f"unmapped {b} {m}")
TRANS = [('COLD_2', None, -0.15), ('COLD_3', None, -0.15), ('COLD_4', None, -0.15), ('COLD_5', None, -0.15),
         ('INTRO', None, -0.3), ('BITE1', None, -0.3), ('A1', None, -0.3), ('PERP', None, -0.3), ('CONJ1', None, -0.3),
         ('CE', 2050.33, -0.3), ('TL', 2487.2, -0.3), ('TL', 2750.5, -0.3), ('PERPFIN', None, -0.3),
         ('BITE2', None, -0.3), ('CARD_END', None, -0.3)]
CARDS = [('A2', 340.6, 'c_card', 10), ('A3', 762.0, 'c_factory', 13), ('CONJ1', 1640.0, 'c_conj', 12),
         ('CONJ2', 1748.0, 'c_shark', 10), ('CE', 2212.0, 'c_ecc', 12), ('TL', 2519.0, 'c_idlist', 14),
         ('TL', 2703.5, 'c_trace', 12), ('TL', 2790.0, 'c_ledger', 14)]
LIKES = [('BITE1', None), ('CONJ1', 1661.0), ('BITE2', None)]
def clash(s, e, what):
    for o in OV:
        if o['start'] < e and o['end'] > s:
            raise SystemExit(f"{what} collides with {o}")
sfx, anim = [], []
for b, m, lead in TRANS:
    cut = blk_start(b) if m is None else to_final(b, m)
    sfx.append({'file': 'sfx_whoosh.wav', 'block': b, 'offset': round(cut + lead - blk_start(b), 3)})
    anim.append({'file': 'wipe.mov', 'start': round(cut - 0.18, 3), 'end': round(cut + 0.22, 3), 'x': 0, 'y': 0})
sfx.append({'file': 'sfx_sting.wav', 'block': 'CARD_END', 'offset': 0.0})
for b, m in LIKES:
    s = blk_start(b) + 0.3 if m is None else to_final(b, m)
    if m is not None and abs(to_final(b, m + 6) - s - 6) > 0.02:
        raise SystemExit(f"likesub {b} {m}: window crosses a splice")
    clash(s, s + 6, f"likesub {b}")
    sfx.append({'file': 'sfx_likesub.wav', 'block': b, 'offset': round(s - blk_start(b), 3)})
    anim.append({'file': 'likesub.mov', 'start': round(s, 3), 'end': round(s + 6, 3), 'x': 0, 'y': 0})
    print(f"likesub {b} final={s:.1f} ({int(s//60)}:{s%60:04.1f})")
for b, m, name, d in CARDS:
    s = to_final(b, m)
    if abs(to_final(b, m + d) - s - d) > 0.02:
        raise SystemExit(f"card {name}: window crosses a splice")
    clash(s, s + d, f"card {name}")
    for a in anim:
        if a['file'] == 'likesub.mov' and a['start'] < s + d and a['end'] > s:
            raise SystemExit(f"card {name} collides with likesub")
    f = f"cards/{name}_{d:g}.mov"
    if not os.path.exists(f):
        subprocess.run([sys.executable, f'{HERE}/cards.py', name, str(d)], check=True)
    anim.append({'file': f, 'start': round(s, 3), 'end': round(s + d, 3), 'x': 0, 'y': 0, 'hide_logo': True})
    print(f"card {name} final={int(s//60)}:{s%60:04.1f}")
anim.sort(key=lambda a: a['start'])
R['sfx'] = sfx; R['anim'] = anim
json.dump(R, open(f'{HERE}/render.json', 'w'), indent=1)
total = CL[-1]['final_start'] + CL[-1]['dur']
print("total", round(total, 1), f"({int(total//60)}:{total%60:04.1f})", "whoosh", sum(s['file'] == 'sfx_whoosh.wav' for s in sfx),
      "wipes", sum(a['file'] == 'wipe.mov' for a in anim), "likesub", sum(s['file'] == 'sfx_likesub.wav' for s in sfx),
      sum(a['file'] == 'likesub.mov' for a in anim))
