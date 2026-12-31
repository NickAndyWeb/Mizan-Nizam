"""Scores Mizan Nizam and the other layouts with the effort model of mizan.py (the Results table).

    python3 tools/score.py

Same rules for every layout: letters without harakat, plus ، . ؟. Where a layout has a لا key, it is used.
The space bar is left out because it costs the same everywhere; the last column shows the effort with it.
"""
from mizan import COST, FINGER, LAYOUT, OLD, PUNCTUATION, SAME_FINGER, SHIFT, positions, read_layout, reference, words


def score(pos, text, shift=SHIFT, punctuation=PUNCTUATION):
    n = shifted = home = pinky = pairs = same = alternate = letters = spaces = 0
    effort = 0.0

    def press(key, sh, count):
        nonlocal n, shifted, home, pinky, effort
        n += count
        effort += count * (COST[key] + shift * sh)
        home += count * (key.startswith('AC') or key == 'BKSL')
        pinky += count * ((FINGER[key][1] == 'p') + sh)          # the other pinky holds Shift
        shifted += count * sh

    for word, count in text:
        i, prev = 0, None
        while i < len(word):
            c = word[i:i + 2] if word[i:i + 2] == 'لا' and 'لا' in pos else word[i]      # لا key of some layouts
            i += len(c)
            key, sh = pos[c]
            press(key, sh, count)
            if prev:
                pairs += count
                alternate += count * (FINGER[prev][0] != FINGER[key][0])
                if FINGER[prev] == FINGER[key] and prev != key:
                    same += count
                    effort += count * SAME_FINGER
            prev = key
        letters += count * len(word)
        spaces += count                                          # one space per word, cost 1
    for c, rate in punctuation.items():
        press(*pos[c], letters * rate)
    chars = letters * (1 + sum(punctuation.values()))
    return dict(effort=effort / chars, with_space=(effort + spaces) / (chars + spaces), shift=100 * shifted / n, same=100 * same / pairs, alternate=100 * alternate / pairs,
                home=100 * home / n, pinky=100 * pinky / (n + shifted))


def layouts():
    return {'Standard': reference('standard'), 'ErgoArabic': reference('ergoarabic'), 'Macintosh': reference('macintosh'),
            'Mizan Nizam v1': positions(read_layout(OLD / '10_version_1')),
            'Mizan Nizam (current)': positions(read_layout(LAYOUT))}


if __name__ == '__main__':
    text = words()
    for shift in (1.1, 2.0):
        table = {name: score(pos, text, shift) for name, pos in layouts().items()}
        base = table['Standard']
        print('\nA Shift press costs %.1f more than a plain press' % shift)
        print('%-22s %8s %7s %12s %12s %9s %7s %11s' % ('', 'effort', 'Shift', 'same finger', 'alternation', 'home row', 'pinky', 'with space'))
        for name, r in table.items():
            print('%-22s %+7.1f%% %6.1f%% %11.1f%% %11.1f%% %8.1f%% %6.1f%% %+10.1f%%' % (
                name, 100 * (r['effort'] / base['effort'] - 1), r['shift'], r['same'], r['alternate'], r['home'], r['pinky'],
                100 * (r['with_space'] / base['with_space'] - 1)))
