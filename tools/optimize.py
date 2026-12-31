"""Rebuilds the layout from scratch with simulated annealing and compares the result with Mizan Nizam.

    python3 tools/optimize.py              the three searches of the document (a few minutes)
    python3 tools/optimize.py --quick      shorter searches

Needs a C compiler (cc). 34 letters get a key each; آ and ؤ stay on Shift with ا and و.
"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from mizan import COST, FINGER, LAYOUT, LETTERS, OLD, SAME_FINGER, positions, read_layout, words

CORE = ['LSGT'] + ['AD%02d' % i for i in range(1, 11)] + ['AC%02d' % i for i in range(1, 11)] + ['AB%02d' % i for i in range(1, 8)]
KEYS = CORE + ['AE11', 'AE12', 'AD11', 'AD12', 'AC11', 'BKSL']
ON_SHIFT = {'آ': 'ا', 'ؤ': 'و'}
FREE = [c for c in LETTERS if c not in ON_SHIFT]
assert len(FREE) == len(KEYS)

# position of each key, to know which keys touch each other
XY = {'LSGT': (1.75, 2), 'AE11': (11.5, -1), 'AE12': (12.5, -1), 'AD11': (12, 0), 'AD12': (13, 0), 'AC11': (12.25, 1), 'BKSL': (13.25, 1)}
XY.update({'AD%02d' % i: (i + 1, 0) for i in range(1, 11)})
XY.update({'AC%02d' % i: (i + 1.25, 1) for i in range(1, 11)})
XY.update({'AB%02d' % i: (i + 1.75, 2) for i in range(1, 8)})

SEVEN = ['سش', 'دذ', 'صض', 'فق', 'هة', 'ىي', 'اأ']
TWELVE = ['سش', 'دذ', 'صض', 'فق', 'هة', 'ىيئ', 'اأإ', 'أء', 'تث', 'رز', 'عغ', 'طظ']


def touching(a, b):
    (xa, ya), (xb, yb) = XY[a], XY[b]
    return (ya == yb and abs(xa - xb) == 1) or (abs(ya - yb) == 1 and abs(xa - xb) <= 0.75)


def letter_effort(pos, text, shift):
    """effort per letter, without punctuation and space"""
    total = effort = 0
    for word, count in text:
        prev = None
        for c in word:
            key, sh = pos[c]
            effort += count * (COST[key] + shift * sh + SAME_FINGER * (prev is not None and prev != key and FINGER[prev] == FINGER[key]))
            total += count
            prev = key
    return effort / total


def problem(text, families, shift=1.5):
    index = {c: i for i, c in enumerate(FREE)}
    n = len(FREE)
    plain, shifted, pairs = [0] * n, [0] * n, [[0] * n for _ in range(n)]
    for word, count in text:
        prev = None
        for c in word:
            i = index[ON_SHIFT.get(c, c)]
            (shifted if c in ON_SHIFT else plain)[i] += count
            if prev is not None:
                pairs[prev][i] += count
            prev = i
    rows = [[n], plain, shifted, *pairs, [COST[k] for k in KEYS],
            *[[SAME_FINGER * (a != b and FINGER[a] == FINGER[b]) for b in KEYS] for a in KEYS],
            *[[int(touching(a, b)) for b in KEYS] for a in KEYS], [shift], [len(families)],
            *[[len(f)] + [index[c] for c in f] for f in families]]
    return '\n'.join(' '.join(map(str, r)) for r in rows)


def run(job):
    exe, text, steps, seed, start = job
    tail = '\n%d %d %f 0.00002 0.05\n' % (steps, seed, 0.03 if start else 0.06)
    tail += '1 ' + ' '.join(map(str, start)) if start else '0'
    out = subprocess.run([exe], input=text + tail + '\n', capture_output=True, text=True, check=True).stdout.split()
    return int(out[1]), float(out[0]), [int(x) for x in out[2:]]


def show(at):
    row = lambda name, last: ' '.join(at['%s%02d' % (name, i)] for i in range(1, last + 1))
    print('      %s | %s %s\n      %s | %s %s\n    %s %s | (number row) %s %s' % (
        row('AD', 10), at['AD11'], at['AD12'], row('AC', 10), at['AC11'], at['BKSL'], at['LSGT'], row('AB', 7), at['AE11'], at['AE12']))


if __name__ == '__main__':
    steps = 3_000_000 if '--quick' in sys.argv else 30_000_000
    text = words()
    v1, now = positions(read_layout(OLD / '10_version_1')), positions(read_layout(LAYOUT))
    base = {s: letter_effort(v1, text, s) for s in (1.1, 2.0)}
    versus = lambda pos: '%+.2f%% / %+.2f%%' % tuple(100 * (letter_effort(pos, text, s) / base[s] - 1) for s in (1.1, 2.0))
    print('Effort per letter compared with version 1, with a Shift press at 1.1 / 2.0\n')
    print('Mizan Nizam (current): %s' % versus(now))
    mine = [KEYS.index(now[c][0]) for c in FREE]
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / 'anneal')
        subprocess.run(['cc', '-O3', '-o', exe, str(Path(__file__).with_name('anneal.c')), '-lm'], check=True)
        for name, families in [('Best by effort alone', []), ('Seven families kept', SEVEN), ('Every relative next to its base letter', TWELVE)]:
            data = problem(text, families)
            jobs = [(exe, data, steps, s, None) for s in range(10)] + [(exe, data, steps, 100 + s, mine) for s in range(4)]
            with ProcessPoolExecutor(os.cpu_count()) as pool:
                broken, _, best = min(pool.map(run, jobs))
            pos = {c: (KEYS[k], 0) for c, k in zip(FREE, best)}
            pos.update({c: (pos[b][0], 1) for c, b in ON_SHIFT.items()})
            moved = sum(pos[c][0] != now[c][0] for c in FREE if now[c][0] in CORE and c != 'ث')
            print('\n%s: %s, %d of 27 core letters moved, %d families split' % (name, versus(pos), moved, broken))
            show({KEYS[k]: c for c, k in zip(FREE, best)})
