# Mizan Nizam (ميزان نظام)

An Arabic keyboard layout for Ubuntu, built for typing efficiency. *Mizan nizam* means "balance and order".

- **About 13% less effort per letter** than the standard Arabic layout, in a simple effort model (an estimate, not a measured speed).
- **Almost no Shift:** 0.3% of key presses, against 6.7% on the standard layout. Every letter has its own key, except آ and ؤ.
- **Harakat, Arabic digits and Arabic punctuation** are all there.

![The keys of Mizan Nizam](docs/images/mizan_nizam.svg)

*Large: the key alone. Top left: with Shift. Bottom right: with AltGr. Top right: with AltGr+Shift.*

Current version: **4.1** (December 2026). It is the 25th layout of the project: [docs/EVOLUTION.md](docs/EVOLUTION.md) shows the other 24, with a picture of each one and the reason why it was left behind.

## The keys

Columns follow a PC keyboard from left to right. The fingers rest on the home row as usual, with the bumps under ك and ن.

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Top (Q to P) | ج | ى | أ | ع | س | ش | ب | ر | ح | ط |
| Home (A to ;) | ت | ي | ا | ك | ق | ف | ن | ل | م | و |
| Bottom (Z to /) | ض | ص | ة | ه | خ | ذ | د | ، | . | ؟ |

ث is on the key left of Z, right under ت. The other letters are at the right edge:

| Row | Left key | Right key |
| --- | --- | --- |
| Number row, after 0 | ء | ئ |
| Top row, after ط | ظ | غ |
| Home row, after و | إ | ز |

With Shift and AltGr (the right Alt key):

| Key | Shift | AltGr | AltGr + Shift |
| --- | --- | --- | --- |
| ا | آ | ـَ | ـً |
| و | ؤ | ـُ | ـٌ |
| ي |  | ـِ | ـٍ |
| ش |  | ـّ |  |
| س |  | ـْ |  |
| ى |  | ـٰ |  |
| أ |  | ٱ | ـٓ |
| ص |  | ﷺ |  |
| ج |  | ﷻ |  |
| ل |  | ﷲ |  |
| ، | ؛ |  |  |
| . | : | … |  |
| ؟ | ! |  |  |

The number row has the digits ١ to ٠. Shift gives 1 to 0. AltGr gives brackets and quotes:

| Key | Left of 1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Plain | ٫ | ١ | ٢ | ٣ | ٤ | ٥ | ٦ | ٧ | ٨ | ٩ | ٠ |
| Shift | ٬ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 |
| AltGr | ٪ | ( | ) | [ | ] | « | » | " | ' | - | / |
| AltGr + Shift |  | ﴿ | ﴾ |  |  |  |  |  |  |  |  |

The layout is made for ISO keyboards, such as the European ones. US keyboards have no key left of Z, so ث has no key there.

## Install on Ubuntu

```sh
cd layout
bash installa-mizan-nizam.sh
```

Run it as your normal user. It asks for your password once. Then log out and log in again, and switch layouts with Super+Space. After an update of the `xkb-data` package, run it again.

To remove the layout: `bash installa-mizan-nizam.sh --uninstall`

## Learn it

There is a typing trainer for this layout, in a separate project called **Keyboard Trainer**. It runs in the browser, teaches the keys one by one, and works before you install the layout too.

## Results

| Layout | Effort | Presses with Shift | Same-finger pairs | Hand alternation | Home row | Pinky load |
| --- | --- | --- | --- | --- | --- | --- |
| Standard | 0% | 6.7% | 9.5% | 52.1% | 62.5% | 20.4% |
| ErgoArabic | +0.1% | 8.2% | 10.7% | 52.0% | 62.5% | 18.3% |
| Macintosh | +1.5% | 6.7% | 11.9% | 53.2% | 59.7% | 16.4% |
| **Mizan Nizam v4.1** | **−13.5%** | **0.3%** | **2.7%** | **64.3%** | **61.6%** | **14.3%** |

The text is the 50,000 most frequent Arabic words in film subtitles. The space bar is not counted, because it costs the same everywhere; with it, the gain is 11.6%. The method, the rules and the limits are in [docs/DESIGN.md](docs/DESIGN.md).

## What each file does

| File | What it does |
| --- | --- |
| `layout/mizan_nizam` | The layout itself (xkb format). Everything else follows this file |
| `layout/installa-mizan-nizam.sh` | Installs, updates or removes the layout |
| `layout/old/` | The 24 earlier layouts, numbered in order. 10 is version 1 and 24 is version 4.0 |
| `docs/DESIGN.md` | How the layout is designed: method, rules, keys, results and limits |
| `docs/EVOLUTION.md` | Every layout on the way, and why it was discarded |
| `docs/images/` | The pictures of the layouts (drawn by `tools/evolution.py`) |
| `tools/mizan.py` | Shared code: reads the layout files, holds the effort model |
| `tools/score.py` | Prints the results table |
| `tools/evolution.py` | Scores and draws the old layouts |
| `tools/optimize.py`, `tools/anneal.c` | Search for a better layout from scratch |
| `tools/reference_layouts.json` | The keys of the three existing layouts |
| `tests/test_layout.py` | Checks the layouts, the installer, and that the documents agree with them |

```sh
python3 tools/score.py            # downloads the word list the first time
python3 tools/evolution.py        # the tables of docs/EVOLUTION.md
python3 tools/optimize.py         # needs a C compiler
python3 tests/test_layout.py
```

If you change a key in `layout/mizan_nizam`, run `python3 tools/evolution.py --draw` and then the tests: they list what no longer matches.

## Licence

The code and the layouts are under the [MIT licence](LICENSE). The word list is not included: the scripts download it, and it keeps its own licence. See [CREDITS.md](CREDITS.md).
