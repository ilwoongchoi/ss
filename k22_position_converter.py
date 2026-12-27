#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# K22 position converter: latitude and clock time to g band to slot, across every domain.
# Codebook: note2 line 869, g(lambda) with eight intervals.
#
# English only from 2026-12-27. Comments, docstrings and printed labels are English.
# The CSV column names it reads are legacy Korean and stay verbatim until
# K22_MASTER_FULL_128.csv itself is retranslated; renaming them now would break the lookup.
import csv, os
DIR = os.path.dirname(os.path.abspath(__file__))

# English output name -> legacy CSV column name
COLS = [
    ('slot', '\uc2ac\ub86f'),
    ('K22', 'K22'),
    ('K10', 'K10'),
    ('element', '\uc6d0\uc18c'),
    ('particle_L1', '\uc785\uc790(L1)'),
    ('food_biochemistry_L2', '\uc74c\uc2dd\uc0dd\ud654\ud559\ubd84\uc790(L2)'),
    ('brain_chemistry_L3', '\ub1cc\ud654\ud559(L3)'),
    ('soil_L4', '\ud1a0\uc591(L4)'),
    ('rock', '\uc554\uc11d'),
    ('country', '\ub098\ub77c'),
    ('dim_8D', '8D\ucc28\uc6d0'),
    ('phonon_mode_8', '\ud3ec\ub17c8\ubaa8\ub4dc'),
]

def g_band(lat):
    """Latitude to g interval (note2 line 869): 0 below 37, 1 37-39, 2 39-41, 3 41-51.75,
    4 51.75-53.2, 5 53.2-54.4, 6 54.4-55.9, 7 at or above 55.9."""
    if lat is None or lat < 33: return None
    for i, (lo, hi) in enumerate([(33, 37), (37, 39), (39, 41), (41, 51.75), (51.75, 53.2), (53.2, 54.4), (54.4, 55.9)]):
        if lo <= lat < hi: return i
    return 7 if lat >= 55.9 else None

def t_window(hour):
    """Clock time to the five torus phases (K22_MASTER_FULL_128.csv)."""
    if hour < 3:   return ('AB_wrap',   '21-3h Barnard/quark g+d')
    if hour < 9:   return ('A_accum',   '3-9h Earth/photon gamma+h')
    if hour < 15:  return ('O_store',   '9-15h Moon/z p+nu')
    if hour < 21:  return ('B_extreme', '15-21h CoMag/w+gluon g+gamma')
    return ('AB_spark', '0-3h Sun/proton r+s')

def load_rows(path=None):
    path = path or os.path.join(DIR, 'K22_MASTER_FULL_128.csv')
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def convert(lat, hour, mbti_key=None):
    """Latitude plus clock time, optionally a composite key, to g band, t window, slot,
    K22 and every domain."""
    g = g_band(lat); tw = t_window(hour % 24)
    out = {'input': {'lat': lat, 'hour': hour}, 'g_band': g, 't_window': tw[0],
           'codebook_basis': 'note2 line 869, g(lambda) eight intervals'}
    rows = load_rows()
    if mbti_key:
        hit = [r for r in rows if r['\ubcf5\ud569\ud0a4'] == mbti_key]
        if hit:
            r = hit[0]
            for en, ko in COLS:
                out[en] = r[ko]
    return out

def verify_all():
    """All 128 rows: encoding, decoding, gates, K10 uniqueness."""
    rows = load_rows()
    enc = dec = gate = 0; k10s = set()
    for r in rows:
        k10, g, h, m, c = int(r['K10']), int(r['g(\uc704\ub3c4\ubc34\ub4dc)']), int(r['h']), int(r['m']), int(r['c'])
        k22 = int(r['K22'])
        if 4096*k10 + 512*g + 16*h + 2*m + c == k22: enc += 1
        c2 = k22 % 2; m2 = (k22//2) % 8; h2 = (k22//16) % 32; g2 = (k22//512) % 8; k10b = k22//4096
        if (k10b == k10 and g2 == g and h2 == h and m2 == m and c2 == c): dec += 1
        if (int(r['b11\ube59\uc0c1']) == (1 if g >= 4 else 0) and int(r['b12\ubc24\uce90\ub9ac\uc5b4']) == (1 if g >= 3 else 0)
            and int(r['b13\uc624\ub85c\ub77c']) == (1 if g >= 7 else 0)): gate += 1
        k10s.add(k10)
    return {'rows': len(rows), 'encoding': f'{enc}/128', 'decoding': f'{dec}/128',
            'gates': f'{gate}/128', 'K10_unique': f'{len(k10s)}'}

if __name__ == '__main__':
    print('exhaustive check:', verify_all())
    for lat, hr in [(36.55, 9), (0.0, 12), (55.9, 21), (51.75, 15)]:
        r = convert(lat, hr)
        print(f'lambda={lat} t={hr}h -> g={r["g_band"]} t_window={r["t_window"]}')
