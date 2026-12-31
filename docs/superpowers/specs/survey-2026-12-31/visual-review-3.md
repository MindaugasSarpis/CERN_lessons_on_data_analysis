# Visual review 3: the 14 decks of 2027 after the theme and typesetting passes (31 Dec 2026)

This is a read-only review (Opus) of the merge of r27-s1b @569e1451 into blocks-2027. Every contact sheet in `r27-merged/<slug>/after/` was read for all 14 decks, with doubtful slides opened at full size from `.qa-shots/<slug>/`. Slide numbers use the `.qa-shots` scheme. Each item was compared with review 2 (`visual-review-2-real-font.md`). "Video not available" appears on 01/4, 10, 66; 02/35, 37, 58; and 13/11, 56, 70, which is expected. The placeholders on 10/10 and 10/66 are gone.

## Broken

- **09/54**: the caption still says "Set both axes to log, then press descend", but the only buttons are linear/log, "best line" and "reset". The follow-up for this slide did not land in this build, or the screenshot is out of date.
- **03/43, 28, 62**: word spaces are lost. Examples are the headers "Whatit does" and "Byhand", and the captions "them.Whether" and "key.No". The no-break rule seems to remove spaces. Check other decks with a text search.
- **03/62**: the code line wraps "-n 1" onto a second line, and the new code-line gate does not catch it. On **03/42**, a wrapped comment leaves "field 1" alone on a line, where it reads like output.
- **Typesetting slips**: 14/62 "lnp₁ + lnp₂" has no space after ln. 14/72 has a √ with no bar. 09/81 shows a raw caret ("x^k"). On 09/62 and 09/63 the hats on b̂ and d̂ᵢ sit beside the letter. 08/61 shows "h = 0.1: − 3.14" with the minus spaced as a subtraction.

## Worse than review 2

- **°C inside formulas** is set in a smaller sans face with a gap before it, which looks patched in. Seen on 06/16, 48 and 09/5, 8, 15, 36, 43, 44, 61. It is probably from the typesetting pass.
- **Mint used as a data colour** rather than for the one marked item:
  - 02/20 fills the whole signed half of the ring.
  - 06/15 and 06/17 use it as a second series.
  - 12/42, 52 and 67 use it as data.
- **10/42**: the Verification and Validation paragraphs are set almost entirely in large accent blue.
- **Text size still swings between neighbouring slides**:
  - Glossary and Symbols tables: 06/89 vs 91, 11/78–79 vs 80–82, 12/77 vs 79.
  - Quiz answers: 04/61 vs 62, and 05/75 is smaller than 72–77.
  - Terminal code: 11/17 is about 12 px, 11/18 about 20 px.
  - Code in deck 03: slide 14 is large, 18 and 65 are small.
- **Tables or captions at about 10–12 px**: 07/40 and 69, 09/27, 10/83–86, 13/42, 14/55, 73 and 75. Side panels in the demos of deck 07 are 10–11 px (20, 22, 27, 29, 31, 40, 45, 58).
- **02/19**: the 64-bit maximum now stays whole, but "0 to" is left alone on the line above.
- **Demos that open nearly empty**: 02/22, 27, 28, 29, 39; 04/43, 48; 05/44, 58. 12/31 shows one row, with about 60% of the slide empty.
- **Ragged formulas** (not aligned on "=") in decks review 2 did not name for this: 07/21, 41, 43, 47, 64; 08/12, 66; 10/31, 45, 71; 11/28; 12/44.
- **11/27**: the demo has an olive plot background, gold stems and a gold sentence. This is off the palette.

## Still open from review 2

- **01**: card headings on two lines (28, 30, 62; 62 also splits the date); 72 cells wrap; 63 purple.
- **02**:
  - Bare-rule header rows on 6, 21, 41, 43, 60, 63 and 77.
  - Headers and first columns wrap on 34, 61 and 63.
  - 52: serif figure with empty side bands.
  - Red where nothing failed on 8 and 68.
  - 3 lists the columns twice.
- **03**: 55 code chips split; 24 strip unreadable; 46 formula columns not aligned.
- **04**: 3 data card about 11 px; 36 source line ends in a lone "·"; small runner code on 18, 22 and 29; 47 heading "zsh (Linux)"; 7, 8 and 56 wrap less but still wrap.
- **05**: 31 "12 424.6" (also on 17 and 30); 29 title breaks inside the quote; 61 "--global" splits; 3 and 7 data cards about 11 px; 29 lone "·".
- **06**: 47 "Before:" with no "After:"; 56 has no y ticks; 60 rotated labels unreadable; serif figures with small ticks on 5, 25 and 69–73; gold on 29 and 77; 34 lone "·"; 9 small runner code.
- **07**: small tables beside large formulas on 40, 43, 44 and 56; 61 title still on two lines.
- **08**: table sizes swing (36, 45 and 49 small; 46, 47 and 54 large); 58 gold; empty header rows on 53 and 54.
- **09**: 60 point labels overlap; viridis on 29 and 60; 54 (see Broken).
- **10**: 58 "For the Curious" pointer; 60 empty header rows; gold on 48, 53 and 72; green outliers on 24, 36 and 72 (also 44, 53 and 74); 68 viridis; 50 Space Grotesk.
- **11**: 10 small demo between empty bands; 6 title breaks before "2026"; runner code on 25, 26 and 30 about 11 px; 51 purple; 34 lone "·"; 3 data card about 11 px.
- **12**: demo cells on 9, 13 and 30 too small; 59 dense code; 32 lone "·"; 62 station names overlap; 79 "k doublings"; serif figures; gold on 39, 47, 52 and 67.
- **13**:
  - Ragged formulas on 21–24 and 41 (and 7).
  - Tiny figures on 30 and 38.
  - 65–69 are still five alike table cards: restyled, with no picture added.
  - 34 lone "·".
  - Space Grotesk on 37, 48, 52 and 53.
  - Purple and gold on 12, 35 and 55.
  - 71 "What" column wraps to 4 lines.
- **14**: 30 lone "·"; tiny tables on 42, 44 and 57; 58 yellow bars; 65 viridis; purple on 15–18, 20–22, 41 and 46.

Not yet seen fixed anywhere: matplotlib figures in a serif face, the lone "·" on machine-check slides, and bare-rule header rows.

## Fixed

| Deck | Fixed | Doubtful |
|---|---|---|
| 01 | 5 | – |
| 02 | 1 (+19 half) | 19 |
| 03 | 6 (+23 better) | – |
| 04 | 5 (+7, 8, 56 better) | 41: no longer clipped, but the grid is centred and sparse |
| 05 | 7 (+45, 48 better) | – |
| 06 | 2 | 30, judged from the sheet |
| 07 | 4 (+61 partly) | – |
| 08 | 3 | – |
| 09 | 4 | 54 is listed as fixed but is not |
| 10 | 6 (incl. 52 fit values, 22 demo) | – |
| 11 | 5 (incl. 47, 50, 67 tables, emoji gap) | 10: the demo has content, but empty bands remain |
| 12 | 3 | 31: shows one row only |
| 13 | 3 | 65–69 |
| 14 | 6 (incl. 26, 28) | – |

All four review-2 Broken items in 04, 10 and 14 are fixed. Cards past the right margin are fixed everywhere, as are most of the split numbers and units.

## Next five

1. Find and fix the lost word spaces (03/28, 43, 62) in the one-line rule. Then text-search every deck for words run together after punctuation.
2. Fix 09/54's caption or button. Make the empty first states of the 02, 04, 05 and 12/31 demos show their content.
3. Set °C, hats, √ and "ln" consistently inside formulas (decks 06, 08, 09, 14). Align formulas on "=" in 07, 08, 10, 12 and 13.
4. Move `figures/src/style.py` to the theme font and palette: serif, purple, gold, viridis, and mint as a data colour. Fix 11/27's gold demo and 10/42's blue text.
5. Use one size for tables, glossaries, quiz answers and terminal code, with nothing below about 14 px. Drop the bare-rule header rows and the lone "·" in source lines.

## Integration notes (course child, after the review)

- r27-l10b @426a41e6 merged after this review: deck 10 slide 74, the "50 rows: 3.1" label now sits clear of the curve (checked at full size; the figure is still in the serif face, as in "Still open"). qa and check-demos 10 pass.
- 09/54 is probably not broken: since r27-l09b the caption reads "Set both axes to log, then press descend.", and LogAxes shows the descend button only once both axes are log, so a screenshot of the opening state has none.
- 03/43 confirmed at full size: the column headings "What it does" and "By hand" render with almost no word space ("Whatit does", "Byhand"). Likely the narrow no-break space the one-line rule puts into short headings; to S1.
