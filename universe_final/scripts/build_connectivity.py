import csv, itertools, json
from collections import defaultdict

SRC = '/home/user/tool-results/tt/thetable_master_128_v7_filled.csv'
OUT = '/home/user/tool-results/um/conn/'

rows = list(csv.DictReader(open(SRC, encoding='utf-8-sig')))
cells = {}
for r in rows:
    k = int(r['K10'])
    cells[k] = {
        'slot': int(r['슬롯']),
        'K10': k,
        'bits': [(k >> (6 - i)) & 1 for i in range(7)],  # b1..b7, MSB first
        'el': r['원소'],
    }
assert len(cells) == 128

# wall = (axis, pattern of the other six bits). Separates the two cells that differ in that bit.
walls = []
wall_index = {}
for axis in range(7):
    for pat in range(64):
        lo = 0
        j = 0
        for i in range(7):
            if i == axis:
                continue
            bit = (pat >> (5 - j)) & 1
            j += 1
            lo |= bit << (6 - i)
        hi = lo | (1 << (6 - axis))
        assert lo in cells and hi in cells
        wid = 'W%03d_%d' % (len(walls), axis + 1)
        wall_index[(axis, pat)] = wid
        walls.append({'wall': wid, 'axis': axis + 1, 'cell_a': lo, 'cell_b': hi,
                      'slot_a': cells[lo]['slot'], 'slot_b': cells[hi]['slot']})

# local edges
c_c = [(w['cell_a'], w['cell_b'], w['wall']) for w in walls]
c_w = []
for w in walls:
    for c in (w['cell_a'], w['cell_b']):
        c_w.append((c, w['wall']))

# wall-wall: two walls meet at a cell (they share a 5-face of that cell)
cell_walls = defaultdict(list)
for w in walls:
    cell_walls[w['cell_a']].append(w['wall'])
    cell_walls[w['cell_b']].append(w['wall'])
w_w = set()
for c, ws in cell_walls.items():
    for a, b in itertools.combinations(sorted(ws), 2):
        w_w.add((a, b))
w_w = sorted(w_w)

import os
os.makedirs(OUT, exist_ok=True)

with open(OUT + 'CELLS_128.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['slot', 'K10', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', 'element'])
    for k in sorted(cells):
        c = cells[k]
        w.writerow([c['slot'], k] + c['bits'] + [c['el']])

with open(OUT + 'WALLS_448.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['wall', 'axis', 'cell_a', 'cell_b', 'slot_a', 'slot_b'])
    w.writeheader()
    w.writerows(walls)

with open(OUT + 'EDGES_LOCAL.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['type', 'from', 'to', 'via'])
    for a, b, wid in c_c:
        w.writerow(['cell-cell', a, b, wid])
        w.writerow(['cell-cell', b, a, wid])
    for c, wid in c_w:
        w.writerow(['cell-wall', c, wid, 'face'])
        w.writerow(['wall-cell', wid, c, 'face'])
    for a, b in w_w:
        w.writerow(['wall-wall', a, b, 'shared-cell'])
        w.writerow(['wall-wall', b, a, 'shared-cell'])

# complete directed sets
n_c, n_w = 128, len(walls)
complete_counts = {
    'cell_to_cell_directed': n_c * (n_c - 1),
    'cell_to_wall_directed': n_c * n_w,
    'wall_to_cell_directed': n_w * n_c,
    'wall_to_wall_directed': n_w * (n_w - 1),
}
complete_counts['total'] = sum(complete_counts.values())

with open(OUT + 'EDGES_COMPLETE.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['type', 'from', 'to'])
    for a in range(128):
        for b in range(128):
            if a != b:
                w.writerow(['cell-cell', a, b])
    for a in range(128):
        for wl in walls:
            w.writerow(['cell-wall', a, wl['wall']])
            w.writerow(['wall-cell', wl['wall'], a])
    wid_list = [wl['wall'] for wl in walls]
    for a in wid_list:
        for b in wid_list:
            if a != b:
                w.writerow(['wall-wall', a, b])

summary = {
    'cells': n_c,
    'walls': n_w,
    'local': {
        'cell_cell_undirected': len(c_c),
        'cell_cell_directed': 2 * len(c_c),
        'cell_wall_incidence': len(c_w),
        'cell_wall_directed_both': 4 * len(c_w),
        'wall_wall_undirected': len(w_w),
        'wall_wall_directed': 2 * len(w_w),
    },
    'complete': complete_counts,
}
json.dump(summary, open(OUT + 'CONNECTIVITY_SUMMARY.json', 'w'), indent=1)
print(json.dumps(summary, indent=1))
