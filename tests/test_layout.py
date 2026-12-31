"""Checks the layout file, the installer and that the documents agree with them.

    python3 tests/test_layout.py

Uses libxkbcommon and xkbcomp when they are installed.
The installer runs only on copies of the system files, in a temporary folder.
"""
import ctypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from mizan import LAYOUT, LETTERS, OLD, read_layout      # noqa: E402

XKB = Path('/usr/share/X11/xkb')
MAP = read_layout()


def test_letters():
    """36 letters: 34 with their own key, آ and ؤ on Shift; no character is there twice"""
    plain = {level[0] for level in MAP.values()}
    assert len(MAP) == 48
    assert set(LETTERS) - plain == {'آ', 'ؤ'}
    assert MAP['AC03'][1] == 'آ' and MAP['AC10'][1] == 'ؤ'
    assert MAP['AE11'][0] == 'ء' and MAP['AE12'][0] == 'ئ', 'version 4.1 order'
    assert [c for level in MAP.values() for c, sh in ((level[1], 1),) if c in LETTERS and c] == ['آ', 'ؤ']
    twice = [c for c, n in Counter(c for level in MAP.values() for c in level if c).items() if n > 1]
    assert not twice, twice


def rows():
    """the letter rows as they are written in the documents"""
    row = lambda name, first, last: [MAP['%s%02d' % (name, i)][0] for i in range(first, last + 1)]
    return row('AD', 1, 10), row('AC', 1, 10), row('AB', 1, 10)


def test_documents():
    """README.md and docs/DESIGN.md show the current keys and the current numbers"""
    top, home, bottom = rows()
    design = (ROOT / 'docs' / 'DESIGN.md').read_text(encoding='utf-8')
    for name, row in (('Top', top), ('Home', home), ('Bottom', bottom)):
        assert '| %s | %s |' % (name, ' | '.join(row)) in design, name
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    block = [MAP[k][0] for k in ('AE11', 'AE12', 'AD11', 'AD12', 'AC11', 'BKSL')]
    for text in (design, readme):
        for a, b in zip(block[::2], block[1::2]):
            assert re.search(r'\| %s \| %s \|' % (a, b), text), (a, b)
    for row in (top, home, bottom):
        assert ' | '.join(row) in readme
    table = [[c.strip().replace('ـ', '') for c in line.strip('|').split('|')] for line in readme.splitlines() if line.startswith('|')]
    for key, levels in MAP.items():
        if any(levels[1:]) and not key.startswith('AE') and key != 'TLDE':
            assert levels in table, (key, levels)
    numbers = ['TLDE'] + ['AE%02d' % i for i in range(1, 11)]
    for i, name in enumerate(('Plain', 'Shift', 'AltGr', 'AltGr + Shift')):
        assert [name] + [MAP[k][i] for k in numbers] in table, name
    from score import layouts, score
    from mizan import words
    text = words()
    table = {n: score(p, text) for n, p in layouts().items()}
    base = table['Standard']['effort']
    for name, label in (('ErgoArabic', 'ErgoArabic'), ('Macintosh', 'Macintosh'), ('Mizan Nizam v1', 'Mizan Nizam v1'),
                        ('Mizan Nizam (current)', '**Mizan Nizam v4.1**')):
        r = table[name]
        cells = ['%+.1f%%' % (100 * (r['effort'] / base - 1))] + ['%.1f%%' % r[k] for k in ('shift', 'same', 'alternate', 'home', 'pinky')]
        line = '| ' + ' | '.join([label] + ['**%s**' % c if '**' in label else c for c in cells]).replace('-', '−') + ' |'
        assert line in design, line
        assert line in readme or name == 'Mizan Nizam v1', line


def test_evolution():
    """docs/EVOLUTION.md has every old layout, with today's numbers and pictures"""
    import evolution
    text = (ROOT / 'docs' / 'EVOLUTION.md').read_text(encoding='utf-8')
    assert sorted(p.name for p in OLD.iterdir()) + ['25_version_4.1'] == list(evolution.STORY)
    for name, line in evolution.tables().items():
        assert line in text, line
        assert '<a id="layout-%s"></a>' % name[:2] in text and '(images/%s.svg)' % name in text, name
    for line in evolution.block_table():
        assert line[:-1] in text, line
    drawn = dict(evolution.pictures())
    assert {p.name for p in evolution.IMAGES.iterdir()} == set(drawn)
    for file, svg in drawn.items():
        assert (evolution.IMAGES / file).read_text(encoding='utf-8') == svg, file + ': run tools/evolution.py --draw'
        ET.fromstring(svg)


def test_old_layouts():
    """every old layout is a valid keyboard file"""
    if not (XKB.exists() and shutil.which('xkbcomp')):
        return 'skipped: no xkbcomp here'
    with tempfile.TemporaryDirectory() as tmp:
        symbols = Path(tmp) / 'symbols'
        symbols.mkdir()
        for path in OLD.iterdir():
            shutil.copy(path, symbols / 'mizan_nizam')
            r = compiled(tmp)
            assert r.returncode == 0 and 'rror' not in r.stderr, (path.name, r.stderr)
    return '%d files' % len(list(OLD.iterdir()))


def compiled(tmp):
    """runs xkbcomp on the layout in tmp/symbols/mizan_nizam, the way the desktop loads it"""
    keymap = 'xkb_keymap { xkb_keycodes { include "evdev+aliases(qwerty)" }; xkb_types { include "complete" }; ' \
             'xkb_compat { include "complete" }; xkb_symbols { include "pc+mizan_nizam+inet(evdev)" }; };'
    return subprocess.run(['xkbcomp', '-w0', '-I' + str(tmp), '-I' + str(XKB), '-', str(Path(tmp) / 'out.xkm')],
                          input=keymap, capture_output=True, text=True)


def test_xkb():
    """the real keyboard library gives the same characters on every key and level"""
    if not XKB.exists():
        return 'skipped: no xkb files here'
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / 'symbols').mkdir()
        shutil.copy(LAYOUT, Path(tmp) / 'symbols')
        done = []
        if shutil.which('xkbcomp'):
            r = compiled(tmp)
            assert r.returncode == 0 and (Path(tmp) / 'out.xkm').stat().st_size > 0, r.stderr
            done.append('xkbcomp')
        try:
            lib = ctypes.CDLL('libxkbcommon.so.0')
        except OSError:
            return 'only ' + ', '.join(done or ['nothing']) + ' checked'
        os.environ['XKB_CONFIG_EXTRA_PATH'] = tmp

        class Names(ctypes.Structure):
            _fields_ = [(n, ctypes.c_char_p) for n in ('rules', 'model', 'layout', 'variant', 'options')]
        P, U = ctypes.c_void_p, ctypes.c_uint32
        for f, res, args in [('xkb_context_new', P, [ctypes.c_int]), ('xkb_keymap_new_from_names', P, [P, ctypes.POINTER(Names), ctypes.c_int]),
                             ('xkb_keymap_key_by_name', U, [P, ctypes.c_char_p]), ('xkb_keysym_to_utf32', U, [U]),
                             ('xkb_keymap_num_levels_for_key', U, [P, U, U]),
                             ('xkb_keymap_key_get_syms_by_level', ctypes.c_int, [P, U, U, U, ctypes.POINTER(ctypes.POINTER(U))])]:
            getattr(lib, f).restype, getattr(lib, f).argtypes = res, args
        keymap = lib.xkb_keymap_new_from_names(lib.xkb_context_new(0), ctypes.byref(Names(b'evdev', b'pc105', b'mizan_nizam', b'', b'')), 0)
        assert keymap, 'libxkbcommon cannot load the layout'
        for name, levels in MAP.items():
            key = lib.xkb_keymap_key_by_name(keymap, name.encode())
            assert lib.xkb_keymap_num_levels_for_key(keymap, key, 0) == 4, name
            for i, c in enumerate(levels):
                syms = ctypes.POINTER(U)()
                n = lib.xkb_keymap_key_get_syms_by_level(keymap, key, 0, i, ctypes.byref(syms))
                code = lib.xkb_keysym_to_utf32(syms[0]) if n else 0
                assert (chr(code) if code else '') == c, (name, i, c, hex(code))
        return 'checked with ' + ', '.join(done + ['libxkbcommon'])


def entries(path):
    return [x.findtext('configItem/description') for x in ET.parse(path).iter('layout') if x.findtext('configItem/name') == 'mizan_nizam']


def test_installer():
    """installs, updates and removes on copies of the system files"""
    script = LAYOUT.parent / 'installa-mizan-nizam.sh'
    subprocess.run(['bash', '-n', str(script)], check=True)
    if not (XKB / 'rules' / 'evdev.xml').exists():
        return 'skipped: no xkb files here'
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        root, bin_, state = tmp / 'xkb', tmp / 'bin', tmp / 'sources'
        (root / 'symbols').mkdir(parents=True), (root / 'rules').mkdir(), bin_.mkdir()
        for f in ('evdev.xml', 'base.xml'):
            shutil.copy((XKB / 'rules' / f).resolve(), root / 'rules' / f)
            text = (root / 'rules' / f).read_text(encoding='utf-8')
            (root / 'rules' / f).write_text(re.sub(r'\s*<layout>\s*<configItem[^>]*>\s*<name>mizan_nizam</name>.*?</layout>', '', text, flags=re.S), encoding='utf-8')
        clean = {f: ET.canonicalize((root / 'rules' / f).read_text(encoding='utf-8'), strip_text=True) for f in ('evdev.xml', 'base.xml')}
        (bin_ / 'sudo').write_text('#!/bin/sh\nexec "$@"\n')
        (bin_ / 'gsettings').write_text('#!/bin/sh\nif [ "$1" = get ]; then cat "%s"; else printf "%%s" "$4" > "%s"; fi\n' % (state, state))
        for f in bin_.iterdir():
            f.chmod(0o755)
        env = {k: v for k, v in os.environ.items() if k != 'SUDO_USER'}
        env.update(PATH='%s:%s' % (bin_, env['PATH']), XKB_ROOT=str(root))
        run = lambda *a: subprocess.run(['bash', str(script), *a], env=env, capture_output=True, text=True)
        me = "('xkb', 'mizan_nizam')"
        for start, after in (("[('xkb', 'it')]", "[('xkb', 'it'), %s]" % me), ('@a(ss) []', '[%s]' % me)):
            state.write_text(start)
            for _ in range(2):                              # the second run is an update
                r = run()
                assert r.returncode == 0, r.stderr
                assert (root / 'symbols' / 'mizan_nizam').read_bytes() == LAYOUT.read_bytes()
                assert all(entries(root / 'rules' / f) == ['Arabic (Mizan Nizam)'] for f in clean)
                assert state.read_text() == after
            r = run('--uninstall')
            assert r.returncode == 0, r.stderr
            assert not (root / 'symbols' / 'mizan_nizam').exists() and state.read_text() == start
            assert all(ET.canonicalize((root / 'rules' / f).read_text(encoding='utf-8'), strip_text=True) == c for f, c in clean.items())
        (root / 'symbols' / 'mizan_nizam').write_bytes((OLD / '10_version_1').read_bytes())
        assert run().returncode == 0 and (root / 'symbols' / 'mizan_nizam').read_bytes() == LAYOUT.read_bytes()
        assert run('--wrong').returncode == 2


if __name__ == '__main__':
    failed = 0
    for name, test in [(n, t) for n, t in globals().items() if n.startswith('test_')]:
        try:
            note = test()
            print('ok      %s: %s%s' % (name, test.__doc__, ' (%s)' % note if note else ''))
        except AssertionError as e:
            failed += 1
            print('FAILED  %s: %s\n        %s' % (name, test.__doc__, e))
    sys.exit(failed > 0)
