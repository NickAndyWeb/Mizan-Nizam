"""Scores and draws every layout tried on the way to Mizan Nizam (layout/old/), for docs/EVOLUTION.md.

    python3 tools/evolution.py            prints the two tables and the block table of the document
    python3 tools/evolution.py --draw     also draws the pictures in docs/images/
"""
import sys
from collections import Counter
from html import escape

from mizan import COST, FINGER, LAYOUT, LETTERS, OLD, PUNCTUATION, ROOT, positions, read_layout, reference, words
from score import score

IMAGES = ROOT / 'docs' / 'images'
# file -> (name in the tables, what happened to it, layout it is compared with in the picture)
STORY = {
    '01_first_search': ('First search', 'replaced', None),
    '02_strong_fingers_first': ('Strong fingers first', 'replaced', None),
    '03_harakat_on_shift': ('Harakat on Shift', 'discarded', None),
    '04_harakat_row': ('Harakat row', 'discarded', None),
    '05_relatives_on_shift': ('Relatives on Shift', 'discarded', None),
    '06_continuous_zones': ('Continuous zones', 'replaced', '05'),
    '07_frequency_only': ('Frequency only', 'not chosen', '10'),
    '08_eight_families': ('Eight families', 'not chosen', '10'),
    '09_nine_families': ('Nine families', 'not chosen', '10'),
    '10_version_1': ('Version 1', 'released 10 December', '06'),
    '11_no_middle_columns': ('No middle columns', 'experiment', '10'),
    '12_dhal_on_shift': ('ذ on Shift', 'experiment', '10'),
    '13_version_2': ('Version 2', 'discarded', '10'),
    '14_hamza_block': ('Hamza block', 'discarded', '13'),
    '15_two_hamza_keys': ('Two hamza keys', 'discarded', '14'),
    '16_six_new_keys': ('Six new keys', 'discarded', '15'),
    '17_two_key_punctuation': ('Two-key punctuation', 'discarded', '16'),
    '18_zah_left_of_z': ('ظ left of Z', 'discarded', '16'),
    '19_next_to_relatives': ('Next to the relatives', 'discarded', '18'),
    '20_two_columns': ('Two columns', 'discarded', '19'),
    '21_effort_only': ('Effort only', 'not chosen', '20'),
    '22_relatives_together': ('Relatives together', 'not chosen', '20'),
    '23_eight_letters_moved': ('Eight letters moved', 'not chosen', '20'),
    '24_version_4.0': ('Version 4.0', 'released 13 December', '20'),
    '25_version_4.1': ('Version 4.1', 'released 14 December, current', '24'),
}
RESTING = ['AC01', 'AC02', 'AC03', 'AC04', 'AC07', 'AC08', 'AC09', 'AC10']


def load(name):
    return read_layout(LAYOUT if name == '25_version_4.1' else OLD / name)


def in_order(letters):
    """keeps Arabic letters in keyboard order, left to right, inside a table cell"""
    return '&lrm; '.join(letters)


def percent(x, digits=1):
    return ('%+.*f%%' % (digits, 100 * x)).replace('-', '−').replace('+0%', '0%')


# --- tables --------------------------------------------------------------------------------------
class LetterEffort:
    """effort per letter without punctuation, from letter and pair counts"""
    def __init__(self, text):
        self.single, self.pairs = Counter(), Counter()
        for word, n in text:
            for c in word:
                self.single[c] += n
            for pair in zip(word, word[1:]):
                self.pairs[pair] += n
        self.total = sum(self.single.values())

    def __call__(self, pos, shift):
        effort = sum(n * (COST[pos[c][0]] + shift * pos[c][1]) for c, n in self.single.items())
        for (a, b), n in self.pairs.items():
            x, y = pos[a][0], pos[b][0]
            effort += n * (x != y and FINGER[x] == FINGER[y])
        return effort / self.total


def tables():
    text = words()
    letters = LetterEffort(text)
    standard = reference('standard')
    v1 = positions(load('10_version_1'))
    base = {(s, bool(p)): score(standard, text, s, p)['effort'] for s in (1.1, 2.0) for p in (PUNCTUATION, {})}
    v1_effort = {s: letters(v1, s) for s in (1.1, 2.0)}
    out = {}
    for name, (title, outcome, _) in STORY.items():
        layout = load(name)
        pos = positions(layout)
        marks = PUNCTUATION if '،' in pos else {}
        r = {s: score(pos, text, s, marks) for s in (1.1, 2.0)}
        cells = [name[:2], '[%s](#%s)' % (title, 'layout-' + name[:2])]
        cells += [percent(r[s]['effort'] / base[s, bool(marks)] - 1) + ('' if marks else ' *') for s in (1.1, 2.0)]
        cells += ['%.1f%%' % r[1.1][k] for k in ('shift', 'same')]
        if name >= '13':
            cells += [' / '.join(percent(letters(pos, s) / v1_effort[s] - 1, 2) for s in (1.1, 2.0))]
        else:
            cells += [in_order(layout[k][0] for k in RESTING)]
        out[name] = '| %s |' % ' | '.join(cells + [outcome])
    return out


BLOCK = ['AE11', 'AE12', 'AD11', 'AD12', 'AC11', 'BKSL']
BLOCKS = {'A': 'غئظءإز', 'B': 'ئءظغإز', 'C': 'غئظءزإ', 'D': 'ئظءغإز'}


def block_table():
    text = words()
    letters = LetterEffort(text)
    v1 = positions(load('10_version_1'))
    base = {s: letters(v1, s) for s in (1.1, 2.0)}
    pos = positions(load('24_version_4.0'))
    out = []
    for name, six in BLOCKS.items():
        pos.update({c: (k, 0) for k, c in zip(BLOCK, six)})
        rows = [in_order(six[i:i + 2]) for i in (0, 2, 4)]
        out.append('| %s | %s | %s |' % (name, ' | '.join(rows), ' / '.join(percent(letters(pos, s) / base[s] - 1, 2) for s in (1.1, 2.0))))
    return out


# --- pictures ------------------------------------------------------------------------------------
KEY, GAP, PAD = 56, 4, 14
KEYS = {}               # xkb key -> (x, y) in key widths
for x, y, keys in [(0, 0, ['TLDE'] + ['AE%02d' % i for i in range(1, 13)]), (1.5, 1, ['AD%02d' % i for i in range(1, 13)]),
                   (1.75, 2, ['AC%02d' % i for i in range(1, 12)] + ['BKSL']), (1.25, 3, ['LSGT'] + ['AB%02d' % i for i in range(1, 11)])]:
    KEYS.update({k: (x + i, y) for i, k in enumerate(keys)})
WIDTH = round(13.75 * (KEY + GAP) - GAP + 2 * PAD)
HEIGHT = 4 * (KEY + GAP) - GAP + 2 * PAD
HARAKAT = '\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0653\u0670'
COLOURS = {'letter': ('#ffffff', '#1f2328'), 'harakat': ('#d5efec', '#0b5c55'), 'digit': ('#e7e1fa', '#4a3591'),
           'mark': ('#fde6cf', '#85450c'), 'empty': ('none', '#1f2328')}


def kind(c):
    if not c:
        return 'empty'
    if c in LETTERS:
        return 'letter'
    if c in HARAKAT:
        return 'harakat'
    return 'digit' if c.isdigit() or c == '٫' else 'mark'


def picture(layout, before=None, title=''):
    """SVG of one layout: plain sign large; Shift top left, AltGr bottom right, AltGr+Shift top right.
    Keys with a different sign than in `before` have a dark outline."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
           'font-family="\'Noto Naskh Arabic\', \'Noto Sans Arabic\', \'Geeza Pro\', \'Segoe UI\', Tahoma, Arial, sans-serif" text-anchor="middle">'
           % (WIDTH, HEIGHT, WIDTH, HEIGHT),
           '<title>%s</title>' % escape(title), '<rect width="100%" height="100%" rx="10" fill="#eceff2"/>']
    for key, (kx, ky) in KEYS.items():
        x, y = PAD + round(kx * (KEY + GAP)), PAD + ky * (KEY + GAP)
        levels = layout.get(key, [''] * 4)
        fill, ink = COLOURS[kind(levels[0])]
        changed = before is not None and levels != before.get(key, [''] * 4)
        if changed:
            stroke = 'stroke="#1f2328" stroke-width="2.5"'
        elif not levels[0]:
            stroke = 'stroke="#9aa4ae" stroke-dasharray="3 3"'
        else:
            stroke = 'stroke="#c4ccd4"'
        out.append('<rect x="%d" y="%d" width="%d" height="%d" rx="7" fill="%s" %s/>' % (x, y, KEY, KEY, fill, stroke))
        if key in ('AC04', 'AC07'):          # the bumps of F and J
            out.append('<path d="M%d %dh12" stroke="%s" stroke-width="2"/>' % (x + KEY // 2 - 6, y + KEY - 4, ink))
        for c, dx, dy, size, colour in ((levels[0], 28, 38, 25, ink), (levels[1], 11, 17, 14, '#8a3b12'),
                                        (levels[2], 45, 50, 14, '#0b5c55'), (levels[3], 45, 17, 14, '#4a3591')):
            if c:
                shown = ('ـ' + c) if c in HARAKAT else c
                out.append('<text x="%d" y="%d" font-size="%d" fill="%s">%s</text>' % (x + dx, y + dy, size + 3 * (size == 14 and c in HARAKAT), colour, escape(shown)))
    return '\n'.join(out + ['</svg>', ''])


def pictures():
    number = {name[:2]: name for name in STORY}
    for name, (title, _, before) in STORY.items():
        yield name + '.svg', picture(load(name), load(number[before]) if before else None, 'Layout %s: %s' % (name[:2], title))
    yield 'mizan_nizam.svg', picture(read_layout(LAYOUT), None, 'Mizan Nizam')      # for README.md


if __name__ == '__main__':
    print('\n'.join(tables().values()))
    print('\n' + '\n'.join(block_table()))
    if '--draw' in sys.argv:
        IMAGES.mkdir(exist_ok=True)
        for file, svg in pictures():
            (IMAGES / file).write_text(svg, encoding='utf-8')
