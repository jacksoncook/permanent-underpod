import json
CL = json.load(open('clips.json')); OV = json.load(open('overlays.json'))
R = json.load(open('render.json'))
def blk_start(b): return next(c['final_start'] for c in CL if c['block'] == b)
def to_final(b, m):
    for c in CL:
        if c['block'] == b and 'm0' in c and c['m0'] - 0.01 <= m <= c['m1'] + 0.01:
            return c['final_start'] + (m - c['m0'])
    raise SystemExit(f"unmapped {b} {m}")
TRANS = [('COLD_C', None, -0.15), ('COLD_B', None, -0.15), ('COLD_D', None, -0.15), ('INTRO', None, -0.3),
         ('BITE1_J', None, -0.3), ('B1', None, -0.3), ('B4B', None, -0.3), ('PERP', None, -0.3), ('ANTH_A', None, -0.3),
         ('SPELL', None, -0.3), ('FOOD', None, -0.3), ('L2_A', None, -0.3), ('NSA_A', None, -0.3), ('PERPFIN', None, -0.3),
         ('BITE2_J', None, -0.3), ('CARD_END', None, -0.3)]
PHOTOS = [('FOOD', 3711.0, 'food1.mov', 7), ('FOOD', 3769.0, 'food2.mov', 6)]
LIKES = [('BITE1_J', None), ('ANTH_B', 1925.0), ('BITE2_J', None)]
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
    for o in OV:
        if o['start'] < s + 6 and o['end'] > s:
            raise SystemExit(f"likesub {b} {m} collides with {o}")
    sfx.append({'file': 'sfx_likesub.wav', 'block': b, 'offset': round(s - blk_start(b), 3)})
    anim.append({'file': 'likesub.mov', 'start': round(s, 3), 'end': round(s + 6, 3), 'x': 0, 'y': 0})
    print(f"likesub {b} final={s:.1f} ({int(s//60)}:{s%60:04.1f})")
for b, m, f, d in PHOTOS:
    s = to_final(b, m)
    anim.append({'file': f, 'start': round(s, 3), 'end': round(s + d, 3), 'x': 0, 'y': 0, 'hide_logo': True})
    print(f"photo {f} final={int(s//60)}:{s%60:04.1f}")
anim.sort(key=lambda a: a['start'])
R['sfx'] = sfx; R['anim'] = anim
json.dump(R, open('render.json', 'w'), indent=1)
total = CL[-1]['final_start'] + CL[-1]['dur']
print("total", round(total, 1), f"({int(total//60)}:{total%60:04.1f})", "whoosh", sum(s['file'] == 'sfx_whoosh.wav' for s in sfx),
      "wipes", sum(a['file'] == 'wipe.mov' for a in anim), "likesub", sum(s['file'] == 'sfx_likesub.wav' for s in sfx),
      sum(a['file'] == 'likesub.mov' for a in anim))
for b in ('CARD_TITLE', 'BITE1_J', 'PERP', 'GEMINI', 'FOOD', 'BITE2_J', 'CARD_END'):
    s = blk_start(b); print(b, f"{int(s//60)}:{s%60:04.1f}")
