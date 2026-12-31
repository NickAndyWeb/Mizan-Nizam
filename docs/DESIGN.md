# Mizan Nizam: how the layout is designed

December 2026 · layout version 4.1

## Summary

Mizan Nizam (ميزان نظام, "balance and order") is a custom Arabic keyboard layout for Ubuntu, designed on 9–10 December 2026 and revised on 13–14 December 2026 (version 4.1). In a simple effort model it needs about 13% less finger effort per letter than the standard Arabic layout, and only 0.3% of key presses need Shift, against 6.7% on the standard layout.

The layout balances two goals. Frequent letters sit under the resting fingers, and related characters are grouped logically: almost every letter has its own key, letters that differ only by a dot or a hamza sit close together, Shift is kept for a few rare relatives, and the harakat sit on AltGr over the long vowel they belong to. Each kind of sign (letters, punctuation, numbers) has its own continuous zone.

When the two goals conflicted, frequency won. Logical grouping was used only where it cost almost nothing.

This document explains the current layout: the method, the rules, the keys and the results. The way that led there, with the 24 earlier layouts and the reasons why each one was left behind, is in [EVOLUTION.md](EVOLUTION.md).

## Background

The project started while learning to touch-type on the standard Arabic layout, with a typing trainer that is now a project of its own. The question soon became whether a faster layout exists. The requirements that came out of the discussion:

- Typing speed first, measured on real Arabic text.
- Shift as rarely as possible.
- Harakat, Arabic punctuation and Eastern Arabic numerals (١٢٣) all available.
- A logical arrangement that is easy to memorize, with no isolated keys.
- Ready to relearn the keys from scratch if the gain is real.

## Method

Every layout was scored with the same simple effort model on real Arabic text. The scores compare layouts with each other; they are estimates, not measured typing speeds.

- **Text:** the 50,000 most frequent Arabic words of the [FrequencyWords](https://github.com/hermitdave/FrequencyWords) list (OpenSubtitles 2018), each counted by its frequency, with harakat and tatweel removed. Punctuation was added at fixed rates: ، at 0.94% of letters (from the list), . at 0.8% and ؟ at 0.2% (estimates). The space bar is left out, because it costs the same on every layout.
- **Key cost:** each key has a base cost by row and finger. Home-row keys under the index and middle fingers cost least; ring and pinky fingers, stretches, the bottom row and the number row cost more.
- **Penalties:** a Shift press adds 1.1 (2.0 inside the optimizer, to push characters off Shift). Two letters in a row typed by the same finger on different keys add 1.0.
- **Optimizer:** simulated annealing over the key assignments, 10–16 restarts per run. Repeated runs differ by about 0.5%, so smaller differences count as ties.
- **Layouts:** the real key maps were read from Ubuntu's own keyboard files (xkeyboard-config 2.41) and from the [ErgoArabic](https://github.com/darkstego/ergoarabic) project.

The effort per letter E is:

```math
E = \frac{1}{N}\Big(\sum_{c} f_c \big(b_{k(c)} + p_S\, s_c\big) + \sum_{c_1 c_2} f_{c_1 c_2}\, p_F\, \delta_{\mathrm{finger}}(c_1, c_2)\Big)
```

Here N is the number of letters and punctuation marks, f is a frequency, b the base cost of the key, s = 1 when the character needs Shift, and δ = 1 when two consecutive letters use the same finger on different keys. Besides E, the comparison reports the share of characters typed with Shift, same-finger pairs, hand alternation, home-row share and pinky load.

## Existing layouts compared

No installable alternative was clearly faster than the standard layout: in the model ErgoArabic and Macintosh land within 2% of it (numbers in Results). A real gain needed a layout built for the purpose.

| Layout | Where it is used | Key idea | Letters that need Shift |
| --- | --- | --- | --- |
| Standard Arabic (101, and its AZERTY variant) | Windows, Linux, most physical Arabic keyboards | Positions inherited from Arabic typewriters; لا has its own key | أ إ آ |
| [ErgoArabic](https://github.com/darkstego/ergoarabic) | Included in Ubuntu's keyboard files from xkeyboard-config 2.34 | Only the 30 central keys; drops the لا key; QWERTY punctuation | ذ ض غ ظ ز and the hamza forms |
| Arabic (Macintosh) | Apple computers | Moves ط ذ د ز ر و to the bottom row; Eastern Arabic digits without Shift | ى ء ئ ؤ أ إ آ |
| [Research layouts](https://patents.google.com/patent/US9041657) | Not installable | Letters placed by frequency and letter pairs | Varies |

A 2015 patent from King Saud University reports that its optimized layout is about 9% faster and easier to learn than existing Arabic keyboards. That figure set the expected size of the gain.

## Design criteria

Seven rules define the layout, in order of priority. A rule lower in the list never overrides frequency by more than the model's noise (about 0.5%).

1. **Frequency first.** Every key position comes from letter frequencies and letter pairs in real Arabic text. The most frequent letters sit under the resting fingers.
2. **Continuous zones, no islands.** Letters in the centre, with the rarer ones in a block at the right edge; punctuation at the bottom right; numbers on the number row, with the number separators on the key above Tab.
3. **Base layer = every letter.** 34 of the 36 letters, the three marks ، . ؟, the ten Arabic digits and the decimal separator.
4. **Shift only for rare relatives.**
   - Alif and waw give their rare forms: آ is on Shift+ا, and ؤ is on Shift+و.
   - Punctuation gives its stronger sign (؛ on the comma, : on the full stop, ! on the question mark), an Arabic digit gives the Latin digit, and the decimal separator gives the thousands separator.
   - Where no relative exists, Shift does nothing.
5. **AltGr gives harakat, symbols and formulas.**
   - Each short vowel sits over its long vowel: ـَ on ا,&lrm; ـِ on ي,&lrm; ـُ on و. AltGr+Shift on the same keys gives the tanwin ـً ـٍ ـٌ.
   - Shadda on ش, sukun on س; the Qur'anic signs ـٰ on ى, and ٱ and ـٓ on أ.
   - Brackets and quotes in pairs on the number row, ٪ beside the number separators, … on the full stop, and ﷺ ﷻ ﷲ on the letter each one starts with (ص, ج, ل). AltGr+Shift gives the ornate brackets ﴿ ﴾.
6. **Letter families together when it is free.** Seven families of similar letters sit next to each other: س ش, د ذ, ص ض, ف ق, ه ة, ى ي, ا أ. Version 4 adds three more pairs: ت ث, ط ظ and the hamza forms ء ئ.
7. **The opening bracket always comes first.** In right-to-left text "(" is drawn mirrored by the system. The ornate ﴿ is [classed as opening punctuation and never mirrored](https://codepoints.net/U+FD3F), so it is already drawn for Arabic. In both layers the opening bracket is on key 1 and the closing one on key 2, so ( and ﴿ end up looking alike in Arabic text.

## The final layout

Keys are named by their place on a standard PC keyboard, so the layout works whatever is printed on the keycaps. The resting fingers sit on ت ي ا ك (left hand) and ن ل م و (right hand); the bumps under ك and ن are the usual bumps on F and J.

### Letters and punctuation

Columns 1–10 run left to right across each letter row (Q to P, A to ;, Z to /). An empty Shift cell means Shift adds nothing on that key.

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Top | ج | ى | أ | ع | س | ش | ب | ر | ح | ط |
| Home | ت | ي | ا | ك | ق | ف | ن | ل | م | و |
| Home + Shift |  |  | آ |  |  |  |  |  |  | ؤ |
| Bottom | ض | ص | ة | ه | خ | ذ | د | ، | . | ؟ |
| Bottom + Shift |  |  |  |  |  |  |  | ؛ | : | ! |

The key left of Z (on ISO keyboards such as the Italian one) holds ث, right under ت.

### Right-edge block

Six keys at the right edge, two per row, one row per kind of letter: the hamza forms on the number row, the dotted letters on the top row, إ and ز on the home row. On an ISO keyboard (such as the Italian one) the last key of the home row is the one left of Enter.

| Row | Left key | Right key |
| --- | --- | --- |
| Number row (right of 0) | ء | ئ |
| Top row (right of P) | ظ | غ |
| Home row (right of ;) | إ | ز |

### Harakat and Qur'anic signs on AltGr

The harakat need no keys of their own: each short vowel sits over its long vowel, and Shift adds the tanwin.

| Key | AltGr | AltGr + Shift |
| --- | --- | --- |
| ا | ـَ | ـً |
| ي | ـِ | ـٍ |
| و | ـُ | ـٌ |
| ش | ـّ |  |
| س | ـْ |  |
| ى | ـٰ |  |
| أ | ٱ | ـٓ |

### Number row and AltGr

| Key | Base | Shift | AltGr | AltGr + Shift |
| --- | --- | --- | --- | --- |
| Left of 1 | ٫ | ٬ | ٪ |  |
| 1 | ١ | 1 | ( | ﴿ |
| 2 | ٢ | 2 | ) | ﴾ |
| 3 | ٣ | 3 | \[ |  |
| 4 | ٤ | 4 | \] |  |
| 5 | ٥ | 5 | « |  |
| 6 | ٦ | 6 | » |  |
| 7 | ٧ | 7 | " |  |
| 8 | ٨ | 8 | ' |  |
| 9 | ٩ | 9 | - |  |
| 0 | ٠ | 0 | / |  |

Four more AltGr signs sit on letter keys: ﷻ on ج, ﷲ on ل, ﷺ on ص, and … on the full stop. AltGr is the right Alt key.

## Results

All layouts were scored by the same script (`tools/score.py`) on the same word list, punctuation included, with a Shift press counted at 1.1 times a plain press. Effort is the estimated cost per letter compared with the standard layout. Where a layout has a key for لا, that key is used.

| Layout | Effort | Presses with Shift | Same-finger pairs | Hand alternation | Home row | Pinky load |
| --- | --- | --- | --- | --- | --- | --- |
| Standard | 0% | 6.7% | 9.5% | 52.1% | 62.5% | 20.4% |
| ErgoArabic | +0.1% | 8.2% | 10.7% | 52.0% | 62.5% | 18.3% |
| Macintosh | +1.5% | 6.7% | 11.9% | 53.2% | 59.7% | 16.4% |
| Mizan Nizam v1 | −12.9% | 3.1% | 3.0% | 64.2% | 61.7% | 14.6% |
| **Mizan Nizam v4.1** | **−13.5%** | **0.3%** | **2.7%** | **64.3%** | **61.6%** | **14.3%** |

How to read the columns: *presses with Shift* is the share of key presses that need Shift; *same-finger pairs* and *hand alternation* are shares of consecutive key pairs inside a word; *home row* is the share of presses on the home row; *pinky load* is the share of all presses, Shift included, made by a little finger. Lower is better for effort, Shift, same-finger pairs and pinky load; higher is better for the other two.

If the space bar is counted too, the gain is 11.6%, because the space costs the same on every layout. If a Shift press costs twice a plain press, the gain is 16.7% (14.4% with the space bar).

Most of the gain comes from three things: same-finger pairs fall to less than a third, Shift almost disappears, and the hands alternate more often. The home-row share does not improve, because the standard layout already puts many frequent letters there.

Version 4.1 needs about 0.7% less effort than version 1, or 2.6% less if a Shift press costs twice a plain press.

### The price of grouping

Keeping families of similar letters next to each other costs effort. The optimizer was run with more and more families required:

| Families kept together | Extra effort |
| --- | --- |
| 4 (by frequency alone) | 0 |
| 7 (chosen) | +0.25% |
| 8 (adding ج ح خ) | +0.63% |
| 9 (adding ب ت ن ي) | +1.18% |

The run-to-run noise of the optimizer is about 0.5%, so seven families are practically free, while eight or nine start to cost real effort. That is why the layout stops at seven.

For version 4 the optimizer was run again from scratch, with every letter except آ and ؤ on its own key. Compared with version 1 (letters only):

| Layout | Effort vs v1 (Shift ×1.1) | Effort vs v1 (Shift ×2.0) | Core letters moved (of 27) |
| --- | --- | --- | --- |
| Best by effort alone | −1.08% | −2.98% | 19 |
| Seven families kept | −0.79% | −2.70% | 8 to 14 |
| Every relative next to its base letter | +0.30% | −1.63% | 20 |
| **Version 4 (chosen)** | **−0.75%** | **−2.66%** | **0** |

Version 4 is within about 0.3% of the best layout found, below the optimizer's noise, and keeps every core key already learned. Forcing every relative next to its base letter (ت ث, ر ز, ع غ, ى ي ئ, ا أ إ) would cost about 1% more than version 4. `tools/optimize.py` repeats these searches; the figures change by about 0.1% from run to run.

## Limitations

- **Estimated, not measured.** The −13.5% comes from a simple cost model (row, finger, Shift and same-finger pairs). Real speed also depends on practice, and nobody has measured it yet on this layout.
- **The text is film subtitles.** It reflects everyday written dialogue. Formal prose or Qur'anic text has somewhat different frequencies, and many more harakat.
- **Two punctuation rates are guesses.** The rates of . and ؟ were estimated; only ، was counted from the list.
- **Harakat need AltGr.** That is fine for everyday text, where harakat are optional, but slower for fully vocalized text such as the Qur'an.
- **ISO keyboards.** The layout assumes an ISO keyboard, such as the Italian one. US-style keyboards have no key left of Z, so ث has no key there, and the key that holds ز sits above Enter instead of beside it.
- **Ubuntu only, for now.** The layout exists only as an xkb file. Windows and macOS would each need their own version, and other computers will still have the standard layout.
- **Room to grow.** Most letter keys still have free Shift and AltGr slots, so new signs can be added later without moving anything.

## Sources

- [FrequencyWords](https://github.com/hermitdave/FrequencyWords): Arabic word frequencies (OpenSubtitles 2018).
- [ErgoArabic](https://github.com/darkstego/ergoarabic): an existing ergonomic Arabic layout, used in the comparison.
- [xkeyboard-config](https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config) 2.41: the key maps of the existing layouts.
- [US patent 9041657](https://patents.google.com/patent/US9041657): King Saud University's optimized Arabic keyboard.
- [U+FD3F on codepoints.net](https://codepoints.net/U+FD3F): the character class and mirroring of the ornate brackets.
