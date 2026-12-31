# How the keyboard evolved

Mizan Nizam is the 25th layout of this project. The other 24 are here: what each one tried, how it scored, and why it was left behind.

The first twelve date from 10 and 11 December 2026 and led to version 1. The next twelve date from 13 December, after the first days of practice, and led to version 4. A last swap on 14 December gave version 4.1, the current layout.

Every layout is a real keyboard file in [`layout/old/`](../layout/old), so you can read it or even install it. The rules of the current layout are in [DESIGN.md](DESIGN.md).

## The story in short

- **The first search already had most of the gain.** Layout 01 needs about 12% less effort than the standard Arabic layout. The current one needs 13.5% less. Everything in between was about using less Shift and making the keys easy to remember.
- **Most drafts were discarded for their logic, not for their score.** Many of the later ones are tied in the model. What changed was how easy it is to say why a sign is where it is.
- **Shift lost its job step by step.** It carried harakat first, then unrelated symbols, then "relatives" of each key. Now only two rare letters need it.
- **The best score did not win.** Layouts 04 and 21 score slightly better than the current one. The section "What the numbers do not show" says why they were not chosen.

## How to read the pictures

- **Large sign in the middle:** the key alone. **Top left:** with Shift. **Bottom right:** with AltGr. **Top right:** with AltGr+Shift.
- **Colours:** white for letters, green for harakat, orange for punctuation, violet for digits. A dashed key is empty.
- **Dark outline:** something on that key changed since the layout named under the picture.
- The bars mark the F and J keys, where the index fingers rest.

## All the layouts

*Effort* is the estimated effort per letter compared with the standard Arabic layout. The second effort column counts a Shift press as twice a plain press, not 1.1 times. *Same finger* is the share of letter pairs typed by one finger on two different keys. *Resting keys* are the eight letters under the fingers at rest, from the left little finger to the right one.

All the numbers come from today's model (`tools/evolution.py`), so they are comparable. While the project was going on the rules changed a few times, and the scores quoted then were a little different.

### 10–11 December: from the first search to version 1

| No. | Layout | Effort | Effort, Shift ×2 | Shift | Same finger | Resting keys | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | [First search](#layout-01) | −12.3% * | −14.8% * | 0.0% | 3.2% | ي&lrm; م&lrm; ا&lrm; ك&lrm; ت&lrm; ن&lrm; ل&lrm; و | replaced |
| 02 | [Strong fingers first](#layout-02) | −13.2% * | −15.7% * | 0.0% | 4.3% | ك&lrm; ت&lrm; ل&lrm; ي&lrm; ن&lrm; ا&lrm; م&lrm; و | replaced |
| 03 | [Harakat on Shift](#layout-03) | −13.4% | −16.7% | 0.1% | 2.6% | ت&lrm; م&lrm; ل&lrm; ع&lrm; ا&lrm; ي&lrm; ن&lrm; د | discarded |
| 04 | [Harakat row](#layout-04) | −13.7% | −17.0% | 0.1% | 3.1% | ه&lrm; م&lrm; ا&lrm; ن&lrm; ي&lrm; ل&lrm; ت&lrm; ك | discarded |
| 05 | [Relatives on Shift](#layout-05) | −13.0% | −15.1% | 2.1% | 2.9% | ت&lrm; ي&lrm; ا&lrm; ك&lrm; ن&lrm; ل&lrm; م&lrm; و | discarded |
| 06 | [Continuous zones](#layout-06) | −13.1% | −14.7% | 3.1% | 3.0% | ت&lrm; ي&lrm; ا&lrm; ن&lrm; ع&lrm; ل&lrm; م&lrm; و | replaced |
| 07 | [Frequency only](#layout-07) | −13.1% | −14.7% | 3.1% | 3.0% | ت&lrm; ي&lrm; ا&lrm; ك&lrm; ن&lrm; ل&lrm; م&lrm; و | not chosen |
| 08 | [Eight families](#layout-08) | −12.5% | −14.2% | 3.1% | 4.2% | ت&lrm; ي&lrm; ا&lrm; ن&lrm; ع&lrm; ل&lrm; م&lrm; و | not chosen |
| 09 | [Nine families](#layout-09) | −12.1% | −13.7% | 3.1% | 4.0% | ر&lrm; م&lrm; ا&lrm; ه&lrm; ن&lrm; ي&lrm; ل&lrm; و | not chosen |
| 10 | [Version 1](#layout-10) | −12.9% | −14.5% | 3.1% | 3.0% | ت&lrm; ي&lrm; ا&lrm; ك&lrm; ن&lrm; ل&lrm; م&lrm; و | released 10 December |
| 11 | [No middle columns](#layout-11) | −10.1% | −11.8% | 3.1% | 2.9% | ك&lrm; م&lrm; ن&lrm; ل&lrm; ا&lrm; ي&lrm; ت&lrm; ع | experiment |
| 12 | [ذ on Shift](#layout-12) | −12.1% | −13.0% | 4.4% | 3.0% | ت&lrm; ي&lrm; ا&lrm; ك&lrm; ن&lrm; ل&lrm; م&lrm; و | experiment |

\* These two drafts have no punctuation, so they are compared with the standard layout on letters only.

### 13–14 December: from version 1 to version 4.1

Here the layouts are so close that the comparison with version 1 says more. It uses letters only, with Shift at 1.1 and at 2.0.

| No. | Layout | Effort | Effort, Shift ×2 | Shift | Same finger | Compared with version 1 | Outcome |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 13 | [Version 2](#layout-13) | −13.0% | −14.9% | 2.7% | 2.7% | −0.21% / −0.47% | discarded |
| 14 | [Hamza block](#layout-14) | −13.1% | −15.6% | 1.5% | 2.7% | −0.31% / −1.39% | discarded |
| 15 | [Two hamza keys](#layout-15) | −13.2% | −15.3% | 2.1% | 2.8% | −0.37% / −1.00% | discarded |
| 16 | [Six new keys](#layout-16) | −13.4% | −16.4% | 0.6% | 2.7% | −0.61% / −2.33% | discarded |
| 17 | [Two-key punctuation](#layout-17) | −13.4% | −16.5% | 0.5% | 2.7% | −0.81% / −2.71% | discarded |
| 18 | [ظ left of Z](#layout-18) | −13.5% | −16.7% | 0.3% | 2.8% | −0.71% / −2.62% | discarded |
| 19 | [Next to the relatives](#layout-19) | −13.5% | −16.7% | 0.3% | 2.7% | −0.75% / −2.66% | discarded |
| 20 | [Two columns](#layout-20) | −13.5% | −16.7% | 0.3% | 2.7% | −0.75% / −2.66% | discarded |
| 21 | [Effort only](#layout-21) | −13.8% | −17.0% | 0.3% | 2.4% | −1.08% / −2.98% | not chosen |
| 22 | [Relatives together](#layout-22) | −12.6% | −15.8% | 0.3% | 4.6% | +0.30% / −1.63% | not chosen |
| 23 | [Eight letters moved](#layout-23) | −13.5% | −16.7% | 0.3% | 2.5% | −0.79% / −2.70% | not chosen |
| 24 | [Version 4.0](#layout-24) | −13.5% | −16.7% | 0.3% | 2.7% | −0.75% / −2.66% | released 13 December |
| 25 | [Version 4.1](#layout-25) | −13.5% | −16.7% | 0.3% | 2.7% | −0.75% / −2.66% | released 14 December, current |

## The questions behind the design

**Is there a faster layout already?** No. ErgoArabic and Apple's Arabic layout were scored first. In the model they land within 2% of the standard one, so a real gain needed a new layout.

**What deserves a key of its own?** An ISO keyboard has 48 keys for signs. Arabic needs 36 letters, 3 common punctuation marks and 10 digits, which already makes 49, and the harakat are 10 more. Something always has to share a key, and each group of drafts gave a different answer:

| Layouts | What shares a key |
| --- | --- |
| 03 | The harakat, with the home-row letters |
| 04 | The Arabic digits, with the harakat |
| 05 to 12 | Six to eight letters, each with its relative |
| 13 to 17 | Two to seven letters; from 14 on, all the harakat too |
| 18 to 25 | Only آ and ؤ among the letters, and all the harakat |

In the current layout 34 letters, 3 punctuation marks, 10 digits and the decimal separator take exactly 48 keys.

**What is Shift for?** First it was a second drawer for whatever did not fit. From layout 05 on, it had one meaning: the relative of the key. Later the count of letters showed that some relatives are not rare at all, so they got their own keys, and Shift kept only the rarest.

**Where do the harakat go?** They had four homes: Shift, the number row, a block at the right edge, and at last AltGr. Two facts decided it. Everyday Arabic is written without harakat, so they should not take good keys. And signs that are used rarely are forgotten, so their place must follow a rule: each short vowel sits on its long vowel.

**Frequency or logic?** Frequency, with one exception: when two layouts differ by less than the noise of the search (about 0.5%), the more logical one wins. This rule settled the letter families (07 to 10) and the right-edge block (19 to 24).

**Why no islands?** Early drafts left single keys far from their group, such as ش and آ in layout 05. Zones without gaps are easier to picture: letters in the centre, punctuation at the bottom right, digits on their row.

## 10–11 December: from the first search to version 1

<a id="layout-01"></a>

### 01 · First search

![Layout 01](images/01_first_search.svg)

- **Idea:** give each of the 36 letters a plain key and let the optimizer place them. It moves letters around at random and keeps what lowers the effort.
- **Result:** about 12% less effort than the standard layout, with no Shift at all. This showed that a new layout was worth the work.
- **Why it was replaced:** the effort model was too simple. All eight resting keys cost the same, so a frequent letter could just as well end up under a little finger.

<a id="layout-02"></a>

### 02 · Strong fingers first

![Layout 02](images/02_strong_fingers_first.svg)

- **Idea:** the same search, with ring and little fingers costing more than index and middle fingers. Apart from the cost of one key at the edge, it is still today's model.
- **Result:** the little fingers do less work, and ي and ن move under the index fingers.
- **Why it was replaced:** it has letters only. Punctuation, digits and harakat had no place, and they could not be added without moving the letters.

<a id="layout-03"></a>

### 03 · Harakat on Shift

![Layout 03](images/03_harakat_on_shift.svg)

- **Idea:** find a place for everything with as little Shift as possible. The search now includes ، . ؟. The digits are on their row, and ؤ is the only letter on Shift. The harakat are on Shift over the home row, with the same finger for the same vowel on both hands. This was the first draft that could be installed.
- **Result:** a very good score. Only 0.1% of presses need Shift.
- **Why it was discarded:** the harakat share their keys with letters that have nothing to do with them, for example ـَ with ع. Nothing links the two signs of a key.

<a id="layout-04"></a>

### 04 · Harakat row

![Layout 04](images/04_harakat_row.svg)

- **Idea:** give the ten harakat a row of their own, without Shift. The digits move to Shift, because there are not enough keys for both.
- **Result:** the best score of the whole first day.
- **Why it was discarded:** the harakat were now in order, but nothing else was. آ, the rarest letter after ؤ, sat beside the digits, while غ, which is more frequent, was in the far left corner. The punctuation was spread over the keyboard, and Shift gave symbols with no link to the letter below them.
- **What stayed:** the idea that every group of signs has its own zone.

<a id="layout-05"></a>

### 05 · Relatives on Shift

![Layout 05](images/05_relatives_on_shift.svg)

- **Idea:** Shift always gives the relative of the key. That is the hamza form (ئ on ى,&lrm; ء on أ,&lrm; إ on ا,&lrm; ؤ on و), the same letter with one more dot (غ on ع,&lrm; ظ on ط), the tanwin on its vowel, the Latin digit on the Arabic one. Where there is no relative, Shift does nothing.
- **Result:** Shift rises to 2.1% of presses, but the whole Shift layer needs no learning.
- **Why it was discarded:** ش and آ were islands, cut off from the other letters. Two obvious pairs were missing: ث on ت, and ز on ر.
- **What stayed:** the meaning of Shift, and the brackets and quotes in pairs on AltGr over the digits.

<a id="layout-06"></a>

### 06 · Continuous zones

![Layout 06](images/06_continuous_zones.svg)

*Outlined: changed since layout 05.*

- **Idea:** no islands. The harakat become a block of two by three keys at the top right, with آ inside it over its sign ـٓ. Two more letters move to Shift (ث and ز), which frees the room for ش. The letters ص and ض are so rare that the search leaves them in the bottom left corner.
- **Result:** four zones without gaps, and two keys still free.
- **Why it was replaced:** nothing was wrong with it. Version 1 adds the letter families and the last signs.
- **Left out on purpose:** ذ,&lrm; ش and خ did not go on Shift over د,&lrm; س and ح, although they look like good pairs. They are too frequent.

<a id="layout-07"></a>
<a id="layout-08"></a>
<a id="layout-09"></a>

### 07, 08, 09 · How many letter families?

Letters with the same shape are easier to find when they are neighbours. The search was repeated with a small prize for each family that stays together: ج ح خ, س ش, د ذ, ص ض, ف ق, ه ة, ى ي, ا أ, ب ت ن ي. The question was how many families are worth their price.

**07 · Frequency only.** Four families end up together by chance.

![Layout 07](images/07_frequency_only.svg)

**08 · Eight families,** with ج ح خ side by side.

![Layout 08](images/08_eight_families.svg)

**09 · Nine families,** with ب ت ن ي together too.

![Layout 09](images/09_nine_families.svg)

*Outlined: different from version 1.*

- **Result:** compared with frequency only, seven families cost 0.3% more effort, eight cost 0.6% and nine cost 1.2%. Two runs of the same search differ by about 0.5%.
- **Why seven:** it is the largest number that stays inside the noise, so it is practically free. With eight the price starts to be real. With nine the frequent ب ت ن ي are forced into worse places.

<a id="layout-10"></a>

### 10 · Version 1

![Layout 10](images/10_version_1.svg)

*Outlined: changed since layout 06.*

- **What it is:** the continuous zones of layout 06 with seven letter families, plus the last signs: ٫ ٬ ٪ on the key left of 1, ﴿ ﴾ over the round brackets, and ﷺ ﷻ ﷲ on AltGr, each on the letter it starts with.
- **Outcome:** the first release, with the name Mizan Nizam, "balance and order". It was used for the first days of practice.

<a id="layout-11"></a>

### 11 · No middle columns

![Layout 11](images/11_no_middle_columns.svg)

*Outlined: different from version 1.*

- **Question:** in version 1 each finger has its own column of three keys, except the index fingers, which also cover the middle columns (T G B and Y H N). Would it be better to empty those columns and use the number row?
- **Result:** no. Even the best arrangement needs 3.2% more effort than version 1. A short sideways step of the index finger, the strongest one, is cheaper than a trip to the number row. The digits would lose their place too.

<a id="layout-12"></a>

### 12 · ذ on Shift

![Layout 12](images/12_dhal_on_shift.svg)

*Outlined: different from version 1.*

- **Question:** ر and ز share a key. Would د and ذ be a better pair?
- **Result:** no. ذ is four times as frequent as ز in the subtitles (1.73% against 0.40% of letters), because it is in very common words such as هذا, ذلك and الذي. Shift would rise from 3.1% to 4.4% of presses.

## 13–14 December: from version 1 to version 4.1

After the first days of practice the 27 core letters felt right. None of them moved again. The question was what the other keys were worth.

<a id="layout-13"></a>

### 13 · Version 2

![Layout 13](images/13_version_2.svg)

*Outlined: changed since version 1.*

- **Idea:** ـٰ and ٱ had a key of their own, but they do not appear even once in the everyday text used for the scores. ء, which is in 0.38% of letters, needed Shift. So ء takes the key, and the two Qur'anic signs go to AltGr.
- **Why it was discarded:** it raised a bigger question. If the harakat are optional in everyday text, why do they hold four keys?

<a id="layout-14"></a>

### 14 · Hamza block

![Layout 14](images/14_hamza_block.svg)

*Outlined: changed since layout 13.*

- **Idea:** the harakat leave their block. Each short vowel goes on AltGr over its long vowel (ـَ on ا,&lrm; ـِ on ي,&lrm; ـُ on و), and AltGr+Shift gives the tanwin. Shadda goes on ش and sukun on س, the first letters of their Arabic names. The hamza forms take the free block.
- **Result:** Shift falls from 2.7% to 1.5% of presses.
- **Why it was discarded:** آ fits better on Shift+ا, where the rule of the relatives expects it. And ؤ and ئ looked too rare for keys of their own.
- **What stayed:** the places of the vowels, the tanwin, shadda and sukun. They are still the same today.

<a id="layout-15"></a>

### 15 · Two hamza keys

![Layout 15](images/15_two_hamza_keys.svg)

*Outlined: changed since layout 14.*

- **Idea:** only ء and إ get a key. The other hamza forms go back to Shift, and آ moves to Shift+ا.
- **What the count said:** إ is the most frequent of all the relatives (0.78% of letters). ئ is not so rare after all (0.34%, about like غ). Only ؤ is (0.08%).
- **Why it was discarded:** four keys at the right edge were empty, while ث ز غ ئ still needed Shift. Together they are 1.6% of letters.

<a id="layout-16"></a>

### 16 · Six new keys

![Layout 16](images/16_six_new_keys.svg)

*Outlined: changed since layout 15.*

- **Idea:** ث ز غ ئ إ ء all get a key, in two columns: hamza forms on the left, letters with one more dot on the right.
- **Result:** Shift falls from 2.1% to 0.6% of presses, the largest drop of this round.
- **Why it was discarded:** ظ was the only dotted letter still on Shift.

<a id="layout-17"></a>

### 17 · Two-key punctuation

![Layout 17](images/17_two_key_punctuation.svg)

*Outlined: changed since layout 16.*

- **Idea:** make room for ظ by putting six punctuation marks on two keys. One key has the pauses inside a sentence (، ؛ :), the other has the ends of a sentence (. ؟ !).
- **Why it was discarded:** one key was still free, the one left of Z. With ظ there, the punctuation could stay as it was and ؟ kept its own key.

<a id="layout-18"></a>

### 18 · ظ left of Z

![Layout 18](images/18_zah_left_of_z.svg)

*Outlined: changed since layout 16.*

- **Idea:** ظ takes the last free key. Only آ and ؤ are left on Shift.
- **Why it was discarded:** it looked irregular. ظ, a very rare letter, was far from ط and easy to forget. ث, which is used more, was far from ت.

<a id="layout-19"></a>

### 19 · Next to the relatives

![Layout 19](images/19_next_to_relatives.svg)

*Outlined: changed since layout 18.*

- **Idea:** ث goes left of Z, right under ت, and ظ goes next to ط. The hamza forms make a chain that climbs from إ to ئ, the rarer the higher.
- **Result:** a little better than layout 18, and more regular.
- **Why it was discarded:** the rule was not clean. غ and ز only filled the places that were left. ث stayed under ت for good.

<a id="layout-20"></a>

### 20 · Two columns

![Layout 20](images/20_two_columns.svg)

*Outlined: changed since layout 19.*

There are 720 ways to arrange the six letters of the block. All of them were scored. The best and the worst are only 0.24 points apart, and 120 of them are within 0.05 points of the one that was chosen, so the choice was about logic. These four had the clearest rules:

| Block | Number row | Top row | Home row | Compared with version 1 | Rule |
| --- | --- | --- | --- | --- | --- |
| A | غ&lrm; ئ | ظ&lrm; ء | إ&lrm; ز | −0.75% / −2.66% | Each letter near its relative; غ and ز fill the gaps |
| B | ئ&lrm; ء | ظ&lrm; غ | إ&lrm; ز | −0.75% / −2.66% | One row per kind of letter (chosen) |
| C | غ&lrm; ئ | ظ&lrm; ء | ز&lrm; إ | −0.60% / −2.51% | Dotted letters on the left, hamza forms on the right; إ moves |
| D | ئ&lrm; ظ | ء&lrm; غ | إ&lrm; ز | −0.76% / −2.66% | Hamza forms on the left, dotted letters on the right, the rarer the higher |

- **Layout 20** is D with ظ and غ swapped, to bring ظ to the same row as ط.
- **Why it was not kept:** B won in the end. It costs the same, each of its rows has a reason, and ظ is right next to ط.

<a id="layout-21"></a>
<a id="layout-22"></a>
<a id="layout-23"></a>

### 21, 22, 23 · Starting again from zero

Before the release, one last check: was there a better layout somewhere else, even with every letter in a new place? A faster optimizer, written in C, searched three times with different rules.

**21 · Effort only.** No grouping at all.

![Layout 21](images/21_effort_only.svg)

**22 · Relatives together.** Every relative next to its base letter: ت ث, ر ز, ع غ, ط ظ, ى ي ئ, ا أ إ, أ ء.

![Layout 22](images/22_relatives_together.svg)

**23 · Eight letters moved.** The seven families of version 1, everything else free.

![Layout 23](images/23_eight_letters_moved.svg)

*Outlined: different from layout 20.*

- **21** is only 0.3% better than version 4, inside the noise. It would move 19 of the 27 core letters, with no rule to remember them.
- **22** is the most logical, but it costs about 1% more than version 4 and moves 20 core letters.
- **23** is tied with version 4. It moves 8 core letters, among them و and د, and scatters the hamza forms.
- **Conclusion:** version 4 is already close to the best this model can give, and it keeps every key already learned.

<a id="layout-24"></a>

### 24 · Version 4.0

![Layout 24](images/24_version_4.0.svg)

*Outlined: changed since layout 20.*

- **What it is:** block B, one row per kind of letter. The rare hamza forms are at the top, ظ and غ in the middle next to ط, and the two most frequent, إ and ز, on the home row.
- **Outcome:** released on 13 December.

<a id="layout-25"></a>

### 25 · Version 4.1, the current layout

![Layout 25](images/25_version_4.1.svg)

*Outlined: changed since version 4.0.*

- **What changed:** ء and ئ swapped places. ء is a little more frequent in the subtitles (0.38% against 0.34%), so it gets the nearer key. The model sees no difference between the two keys, but the little finger does.
- On 26 December the file also got a small fix: with this layout alone, Ubuntu's own signs `|` and `>` could still appear on the keys of ز and ث.

## Ideas that never became a layout

- **A hamza key that combines.** Press ء, then the letter that carries it: ء and then ا would give أ. It matches the grammar, but أ alone is 3.8% of letters, so the four forms would need 5% more key presses and about 8% more effort.
- **A hamza key that chooses by itself.** The right form depends on the vowels, and everyday text does not write them. A dictionary that always takes the most common spelling would be wrong about once every 90 words, mostly between أن and إن, which are two different words.
- **More pairs on Shift.** ش on س and خ on ح follow the rule too, but these letters are about twice as frequent as ز or ء.
- **Letters of other languages** (ڤ پ چ گ ژ). Each language is better served by its own layout.
- **Direction marks, tatweel and the full set of Qur'anic marks.** They were discussed and left out, to keep the layers simple.
- **A phone version.** With one finger the rules change: what counts is the distance between two taps, not which finger does the work. The study ended with 24 keys in four rows, where rare letters share a key with their relative. It would be a project of its own.

## What the numbers do not show

- **Layout 04 scores a little better than the current one** (−13.7% against −13.5%). It has the Arabic digits on Shift, and the model does not count digits, because the word list has none. It also has no rules to help the memory, and the model does not count that either.
- **Differences below 0.5% are ties.** In the second table almost everything after layout 15 is a tie. Those choices were made for logic, and the table only shows that they cost nothing.
- **All of this is an estimate.** The model adds up rows, fingers, Shift and same-finger pairs on film subtitles. It says nothing about real speed.

## Repeat it

```sh
python3 tools/evolution.py          # prints the tables of this page
python3 tools/evolution.py --draw   # draws the pictures again
```

To try an old layout, copy its file over `layout/mizan_nizam` and run the installer. Copy the current file back to return.
