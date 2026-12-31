"""Shared code: reads xkb layout files, the word list, and holds the effort model.

The layout file in layout/mizan_nizam is the single source of truth: every script reads it.
"""
import hashlib
import json
import re
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYOUT = ROOT / 'layout' / 'mizan_nizam'
OLD = ROOT / 'layout' / 'old'
LETTERS = 'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'      # 36 letters

# --- xkb files ---------------------------------------------------------------------------------
KEYSYMS = dict(zip(
    ('hamza maddaonalef hamzaonalef hamzaonwaw hamzaunderalef hamzaonyeh alef beh tehmarbuta teh theh jeem hah khah dal '
     'thal ra zain seen sheen sad dad tah zah ain ghain feh qaf kaf lam meem noon ha waw alefmaksura yeh').split(),
    'ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي'))
KEYSYMS.update(comma='،', semicolon='؛', question_mark='؟', percent='٪', fatha='\u064e', damma='\u064f', kasra='\u0650',
               fathatan='\u064b', dammatan='\u064c', kasratan='\u064d', shadda='\u0651', sukun='\u0652', tatweel='\u0640')
KEYSYMS.update({str(i): chr(0x660 + i) for i in range(10)})
ASCII = dict(parenleft='(', parenright=')', bracketleft='[', bracketright=']', guillemotleft='«', guillemotright='»',
             quotedbl='"', apostrophe="'", minus='-', slash='/', period='.', colon=':', exclam='!', ellipsis='…',
             # only on the old layouts
             at='@', numbersign='#', dollar='$', asciicircum='^', ampersand='&', asterisk='*', percent='%', plus='+', equal='=',
             multiply='×', division='÷', asciitilde='~', grave='`', less='<', greater='>', bar='|', backslash='\\', question='?',
             semicolon=';', underscore='_', braceleft='{', braceright='}')


def char(sym):
    """keysym name -> character ('' for an empty level)"""
    if sym in ('NoSymbol', 'VoidSymbol', ''):
        return ''
    if sym.startswith('Arabic_'):
        return KEYSYMS[sym[7:]]
    if re.fullmatch('U[0-9A-Fa-f]{4,6}', sym):
        return chr(int(sym[1:], 16))
    return sym if len(sym) == 1 else ASCII[sym]


def read_layout(path=LAYOUT):
    """xkb symbols file -> {key: [plain, Shift, AltGr, AltGr+Shift]}"""
    out = {}
    text = re.sub(r'//.*', '', Path(path).read_text(encoding='utf-8'))
    for key, syms in re.findall(r'key\s*<(\w+)>\s*\{\s*\[([^\]]*)\]', text):
        level = [char(s.strip()) for s in syms.split(',')]
        out[key] = (level + [''] * 4)[:4]
    return out


def positions(layout):
    """{character: (key, 0 plain / 1 Shift)}, plain level first"""
    out = {}
    for shift in (0, 1):
        for key, level in layout.items():
            if level[shift] and level[shift] not in out:
                out[level[shift]] = (key, shift)
    return out


def reference(name):
    data = json.loads((ROOT / 'tools' / 'reference_layouts.json').read_text(encoding='utf-8'))
    return {c: tuple(v) for c, v in data[name].items()}


# --- effort model --------------------------------------------------------------------------------
# finger of each key: l/r = hand, i/m/r/p = index, middle, ring, pinky
FINGER = {}
for row, fingers in [('AE', 'lp lr lm li li ri ri rm rr rp rp rp'), ('AD', 'lp lr lm li li ri ri rm rr rp rp rp'),
                     ('AC', 'lp lr lm li li ri ri rm rr rp rp'), ('AB', 'lp lr lm li li ri ri rm rr rp')]:
    for n, f in enumerate(fingers.split(), 1):
        FINGER['%s%02d' % (row, n)] = f
FINGER.update(TLDE='lp', LSGT='lp', BKSL='rp')


def key_cost(key):
    """Effort of one press. 1 = index or middle finger on its resting key."""
    f = 'imrp'.index(FINGER[key][1])
    if key == 'BKSL':                         # ISO key left of Enter, two keys away from the pinky's place
        return 2.2
    if key.startswith('AC'):
        if key in ('AC05', 'AC06'):           # G and H: the index stretches sideways
            return 1.35
        return 1.7 if key == 'AC11' else (1.0, 1.0, 1.15, 1.3)[f]
    if key.startswith('AD'):
        return (1.25, 1.25, 1.5, 1.7)[f] + (0.35 if key in ('AD05', 'AD06') else 0) + (0.5 if key in ('AD11', 'AD12') else 0)
    if key.startswith('AB') or key == 'LSGT':
        return (1.45, 1.5, 1.75, 1.9)[f] + (0.3 if key in ('AB05', 'AB06', 'LSGT') else 0)
    return 2.6 if key == 'TLDE' else 2.3      # number row


COST = {k: key_cost(k) for k in FINGER}
SHIFT = 1.1             # extra effort of a Shift press (2.0 inside the optimizer)
SAME_FINGER = 1.0       # extra effort when one finger types two different keys in a row
PUNCTUATION = {'،': 0.0094, '.': 0.008, '؟': 0.002}      # per letter; only the first rate is measured

# --- text ----------------------------------------------------------------------------------------
WORDS_URL = 'https://raw.githubusercontent.com/hermitdave/FrequencyWords/525f9b560de45753a5ea01069454e72e9aa541c6/content/2018/ar/ar_50k.txt'
WORDS_SHA256 = 'bbe98b4b92902b392bdefa2e555a108fdb42a5dd79d261674be5ab666229e19f'


def words():
    """[(word, count)] from the FrequencyWords list (CC BY-SA 4.0), downloaded once into tools/data/"""
    path = ROOT / 'tools' / 'data' / 'ar_50k.txt'
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        with urllib.request.urlopen(WORDS_URL) as r:
            path.write_bytes(r.read())
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != WORDS_SHA256:
        raise SystemExit('%s is not the expected word list: delete it and run again' % path)
    out = []
    for line in raw.decode('utf-8').splitlines():
        w, n = line.split()
        w = re.sub('[\u064b-\u065f\u0670\u0640]', '', w)          # without harakat and tatweel
        if w and all(c in LETTERS for c in w):
            out.append((w, int(n)))
    return out
