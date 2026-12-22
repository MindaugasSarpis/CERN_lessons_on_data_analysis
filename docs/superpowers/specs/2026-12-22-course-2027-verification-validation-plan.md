# Verification and validation through the course: the final plan

22 December 2026. For a builder who has not seen the proposal. Written from
the worktree `ff2027-renumber` at commit `82202c7` (week numbers after the
move of Algorithms to week 12); "text now" was read from the files at that
commit on 22 December 2026. Nothing in the repository was changed, no deck
was built. Slide numbers are those of `scripts/timing-model.mjs`; each is
given with its `# ` title, which is the anchor. Another session edits the
workbook pages now: on a page, find the place by its heading, not by a line
number. Lecture 14 is redesigned at the same time: its part here uses the
numbering of `/tmp/design14/plan14.md` (machine check on slides 29–30, the
table on slide 55, 119.0 min).

Contents: 1 the decision · 2 the two terms and the rule for classing a
check · 3 the component · 4 the fourteen lectures · 5 the table for the end
of Lecture 14 · 6 the seminars · 7 the workbook page, in full · 8 where the
terms meet physics practice · 9 what the thread does not claim · 10 open
points.

---

## 1. The decision

The owner's answer of 21 December 2026 (decisions log, question 3):
verification and validation are the thread of the course, built on the
machine check each lecture already has. The plan adds no content and no
slide in thirteen lectures. It adds:

- two labels, each with a fixed key of five words, drawn by the
  `MachineCheck` component on the check slide of every lecture;
- the two terms defined once, in Lecture 1, on the slide that already
  checks the machine's number (+1 min there), and shown a second time in
  Lecture 2, where a number passes one and fails the other;
- one line "by kind" on every lecture page;
- one table at the end of Lecture 14 (slide 55 of plan14.md, 1.5 min,
  inside its 119.0);
- one workbook page, `checks.md`, with all fourteen checks by kind;
- one form for step 3 of every seminar's problem and for the entry of
  `AI_USE.md`.

Kept from the proposal as it was: the definitions, the rule for classing,
the component change, every per-lecture text, the workbook page, the
seminar form. Changed for this plan:

| What | Proposal | Here | Why |
|--|--|--|--|
| Lecture 14's end table | four columns, with "Lectures: 1, 4, 7, …" | three columns: Kind, Check, Recorded | a deck names no other lecture (style guide 2.2); the recorded numbers identify the cases, the workbook page names the lectures |
| Lecture 14's "What an LLM Is Not" with a fourth column "Kind" | a column | the check cell opens with "verify:" or "validate:" (plan14.md, slide 54) | the slide is rebuilt in plan14 on five mechanisms seen in the lecture; two of the proposal's rows had no record |
| Lecture 14's numbers | slides 30, 31, 33, 54–56; 121 → 122 min | slides 29, 30, 32, 53–56; 120.5 → 119.0 min | plan14.md |
| Exact "text now" for each change | partly | given for every tag and line | asked for |

Minutes: Lecture 1 from 115 to 116; Lecture 14 as plan14.md; the other
twelve unchanged. No demo is added.

---

## 2. The two terms, and the rule for classing a check

### 2.1 Sources

| Source | Verification | Validation | Address | Read |
|--|--|--|--|--|
| ISO 9000:2015, as quoted in NIST's glossary from NIST SP 800-160v1r1 | "Confirmation, through the provision of objective evidence, that specified requirements have been fulfilled." | "Confirmation, through the provision of objective evidence, that the requirements for a specific intended use or application have been fulfilled." | https://csrc.nist.gov/glossary/term/verification , https://csrc.nist.gov/glossary/term/validation | by the proposal's author and again for this plan, 22 December 2026 |
| AIAA G-077-1998, as quoted in NASA's glossary | "The process of determining that a model implementation accurately represents the developer's conceptual description of the model and the solution to the model." | "The process of determining the degree to which a model is an accurate representation of the real world from the perspective of the intended uses of the model." | https://www.grc.nasa.gov/www/wind/valid/tutorial/glossary.html | the same |
| JCGM 200:2012, International Vocabulary of Metrology, 2.44 and 2.45 | "provision of objective evidence that a given item fulfils specified requirements" | "verification, where the specified requirements are adequate for an intended use" | https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf | by the proposal's author; not opened again for this plan |
| P. J. Roache, "Verification of Codes and Calculations", AIAA Journal 36 (5), 1998, 696–702 | "solving the equations right" | "solving the right equations" | https://doi.org/10.2514/2.457 | by the proposal's author, in a copy on a university course site; not opened again for this plan |

Roache also: "In a meaningful sense, a code cannot be validated, but only a
calculation (or range of calculations with a code) can be validated."

Not read by anyone for this work, and so on no slide or page until read:
the text of ISO 9000:2015 itself (the words above are NIST's quotation);
IEEE Std 1012; ASME V&V 10; Boehm's own wording of "building the product
right, building the right product".

All sources keep one split: against what was specified, and against the use
or the world. The metrology vocabulary's 2.45 is nearest to the course's
form: validation asks whether the requirements themselves suit the use.

### 2.2 The course's form

Lecture 1 already has the word the split needs: a specification is "the
question with the rule of the file written into it" (`terms.json`, week 1;
Lecture 1, slide 42, "The Same Question, Written as a Specification").

| Term | The course's one line (`terms.json`, week 1) | The key drawn on every check slide |
|--|--|--|
| verification | A check of a result against its specification: the steps were done as written. | the result against its specification |
| validation | A check of a specification against the question: the rows, the definition, the reference and the model suit this use. | the specification against the question |

### 2.3 The rule for classing a check

**By what the check compares the result with, not by the mistake it happens
to catch.**

- Verification compares with something inside the specification: the
  file's written rule (unit, mark, place of a flag), the request as made,
  the same rows by hand, a count of what went in, a second method that
  follows the same specification, a known answer, the source a sentence
  cites.
- Validation compares with something the specification had to choose or
  cannot contain: the words of the question (a decade, an hour, a list),
  which rows and which years, a reference on the same scale, another model
  or range, what is known of the world (a plausible range, a second
  measurement).

Three cases are on the border; the tables of section 4 name each where it
occurs: a plausible range (classed validation: its bounds come from the
world, though it mostly catches a unit read wrongly); a second method
(verification when it follows the same specification, validation when it
changes one choice, which is Lecture 10's own meaning of a cross-check); a
measured cost, a time or a count of steps (classed verification of the
claim "faster").

---

## 3. The component: two labelled lines in place of one

**File:** `lectures/content/components/MachineCheck.vue`. `part="check"`
gains two props, `verify` and `validate`. The label and its key are drawn by
the component, so every deck reads the same words and stands alone (style
guide 3.1: a later deck defines a term again on its slide, in the same
words). The old `check` prop stays for the 2026 decks.

```vue
defineProps({
  part: { type: String, default: 'answer' },
  asked: { type: String, default: '' },
  tool: { type: String, default: '' },
  date: { type: String, default: '' },
  ran: { type: String, default: '' },
  hand: { type: String, default: '' },
  machine: { type: String, default: '' },
  check: { type: String, default: '' },
  verify: { type: String, default: '' },
  validate: { type: String, default: '' },
})
```

```vue
<template v-if="part === 'check'">
  <slot />
  <template v-if="verify || validate">
    <p class="machine-check-line"><strong>Verification</strong> <span class="machine-check-key">the result against its specification</span>: {{ verify }}</p>
    <p class="machine-check-line machine-check-second"><strong>Validation</strong> <span class="machine-check-key">the specification against the question</span>: {{ validate }}</p>
  </template>
  <p v-else-if="check" class="machine-check-line">{{ check }}</p>
</template>
```

```css
.machine-check-key { color: var(--dim); }
.machine-check-second { margin-top: 0.2rem; }
```

Header comment of the component, in place of its `part="check"` example:

```text
    <MachineCheck part="check"
      verify="the same years by hand: +0.054 °C per decade again"
      validate="the start year; a ± of one standard error or two; a straight line, with 12 years in a row above it">

  part="check": the slot (a table), then two lines in the accent colour, each
  opened by its label and the label's key in --dim: "Verification, the
  result against its specification" and "Validation, the specification
  against the question". The keys are the meanings of terms.json.
```

Also:

- `lectures/content/slides/99_Kit_Gallery.md`, line 393. Now:
  `<MachineCheck part="check" check="The same years by hand: the same slope? Its start year: named? Its ±: given, and from what?">`.
  To put: the tag of the header comment above.
- `scripts/check-style.mjs`: one rule for decks marked `"style": 2027`: a
  `<MachineCheck part="check">` carries both `verify` and `validate`
  (level: error once all fourteen are changed).
- Cost on a slide: one more line of text than today (about 22 px) where the
  present check line is one line long; nothing where it is two. Each of the
  fourteen check slides goes through `pnpm qa --only <slug>`. The ones with
  least room: Lecture 5 slide 31 (a table, two terminal steps, a caption),
  Lecture 3 slide 46, Lecture 4 slide 37, Lecture 10 slide 37, Lecture 14
  slide 30 (a table and a figure). Where a slide overflows, its `note-text`
  caption moves into the note.
- **Fallback without the component change:** the same texts in the present
  prop, `check="Verification: … Validation: …"`. The key is then on no
  slide but Lecture 1's.

---

## 4. The fourteen lectures

For each: the files, the check slide with its text now and the text to put,
every check classed with what is on record, other lines, the lecture page's
line, the minutes. Decks are in `lectures/content/slides/`, pages in
`lectures/workbook/docs/lectures/`. The page's new line goes directly under
its heading "### The machine check (slides …)". Minutes are the decks' own
(`node scripts/timing-report.mjs`, 22 December 2026).

### Lecture 1, Information and Data: 115 → 116 min

**Files:** `01_Information_and_Data.md`; `lecture_1.md`;
`lectures/content/terms.json`; `lectures/content/glossary/2027/01.md`.

The two terms are introduced here, on slide 44, by the example the lecture
already has: the mean maximum of July 2025, 24.7 °C from 26 of 31 days. The
record has one of each outcome: a verification that failed without moving
the number (one chat of three read the quality flag at the first place,
which is empty for every maximum of the file), and a validation left open
on the slide and closed later in the lecture (26 measured days stand for a
month of 31; slides 51–53 turn that into 23.5 to 25.3 °C).

| Check | Kind | On record |
|--|--|--|
| days used | verification | 26 of 31, by hand and in three of three chats |
| quality flag at the second place | verification | 0 of 26 by hand; two chats said nothing of flags, one read the first place |
| plausible range, 15–35 °C | validation (border, 2.3) | 24.7 °C, three of three |
| 26 days for a month of 31 | validation; not named as a check today | the 5 blank days named and left out, three of three; by hand 23.5 to 25.3 °C (slides 51–53) |
| as a specification | both kinds asked for in the prompt | 24.72 °C, 26 used, 5 left out, 0 flagged at the second place, three of three |

**Slide 44, "The Checks of the Machine's Number" (line 1063). Text now:**

```md
# The Checks of the Machine's **Number**

<MachineCheck part="check" check="Each check needs the file's rule, not code: a range, a count, a flag at its place.">

| Check | By hand | The machine |
|--|--|--|
| plausible range, 15–35 °C | 24.7 °C | 24.7 °C, three of three |
| days used | 26 of 31 | 26 of 31, three |
| quality flags | 0 of 26 | two unchecked, one misread |
| as a specification | 24.7 °C | 24.72 °C, three of three |

</MachineCheck>

<div class="note-text mt-sm">A machine check: the number by hand, the machine's number, and the check that tells them apart.</div>

<!--
**Say:** three checks that take a minute and need no code: a plausible range for a July afternoon in Vilnius, a count of days, a flag. Here the tool was right, and the checks are how we know; one chat read the quality flag from the first place, which is empty for every maximum of this file, so its error did not show in the number.
**Say:** asked as a specification, all three reported 26 days used, 5 left out, 0 flagged, the flag read at the second place.
(~3 min)
-->
```

**Text to put:**

```md
# The Checks of the Machine's **Number**

<MachineCheck part="check"
  verify="the days used; the quality flag, read at its second place"
  validate="a July afternoon in Vilnius, 15–35 °C; 26 days standing for a month of 31">

| Kind | Check | By hand | The machine |
|--|--|--|--|
| verification | days used | 26 of 31 | 26 of 31, three |
| verification | quality flag, at the second place | 0 of 26 | two unchecked, one read at the first place |
| validation | a July afternoon in Vilnius, 15–35 °C | 24.7 °C | 24.7 °C, three of three |
| validation | 26 days for a month of 31 | 5 blank, left out | 5 blank, named and left out, three |
| | as a specification | 24.7 °C | 24.72 °C, three of three |

</MachineCheck>

<div class="note-text mt-sm">A machine check: the number by hand, the machine's number, and the check that tells them apart.</div>

<!--
**Say:** two kinds of check. Verification sets the result against its specification: were the steps done as written? The days were counted, 26; the flag has its place, the second. Validation sets the specification against the question: is the mean of 26 measured days the mean maximum of July? The fourth row is open: nobody has said how far five blank days can move it.
**Say:** here the tool was right, and the checks are how we know. One chat read the quality flag from the first place, which is empty for every maximum of this file: a step done wrong that the number did not show.
**Say:** asked as a specification, all three reported 26 days used, 5 left out, 0 flagged, the flag read at the second place.
(~4 min)
-->
```

**Slide 53, "What Goes with the Number 24.7 °C": one line added to the note, before its `(~2.5 min)`:**

```md
**Say:** the second card closes the validation left open at the machine check: 26 measured days stand for the month to within 23.5 to 25.3 °C, if no blank day lay outside the month's own range.
```

**Slide 56 (Recap), row "Rule" (line 1391).** Now:
`| Rule | find unit, mark, flags; take a mean, a share; check a machine's number |`.
To put:
`| Rule | find unit, mark, flags; take a mean, a share; verify and validate a machine's number |`.

**`terms.json`, two entries, week 1:**

```json
{"term": "verification", "meaning": "A check of a result against its specification: the steps were done as written.", "week": 1},
{"term": "validation", "meaning": "A check of a specification against the question: the rows, the definition, the reference and the model suit this use.", "week": 1, "note": "Not the validation set of machine learning, and not the check named Validity in the week on describing data."}
```

**`glossary/2027/01.md`, two rows.** The table holds 25 rows today, the
most the rule allows. Default: `code point` and `licence` leave the table
(each stays defined on its own slide; `character encoding` and `UTF-8`
cover the first slide, `provenance` and `DOI` the neighbouring one), and
these two enter; then `pnpm glossary`. The choice of the two rows that
leave is the deck author's (open point 5).

```md
| verification | | The Checks of the Machine's Number |
| validation | | The Checks of the Machine's Number |
```

**Page `lecture_1.md`.** After the paragraph that ends "… beside the
machine's number and adds the check that tells them apart." (directly above
"### The machine check (slides 43–44)"), a new paragraph:

```md
The checks are of two kinds, named as engineering and computational
science name them. **Verification** sets a result against its
specification: were the steps done as written? On slide 44: the days used
(26 of 31) and the quality flag read at its place (the second).
**Validation** sets the specification against the question: do these
rows, this definition and this reference answer what was asked about the
world? On slide 44: a plausible range for a July afternoon in Vilnius (15
to 35 °C), and 26 measured days standing for a month of 31, which slides
51–53 turn into 23.5 to 25.3 °C. ISO 9000:2015 words the pair as
confirmation "that specified requirements have been fulfilled" and "that
the requirements for a specific intended use or application have been
fulfilled" (quoted from NIST's glossary,
<https://csrc.nist.gov/glossary/term/verification>); P. J. Roache as
"solving the equations right" and "solving the right equations" (AIAA
Journal 36, 1998, 696–702, <https://doi.org/10.2514/2.457>). The chat
that read the flag at the first place failed a verification that its
number did not show. Every lecture's check by kind:
[Course map of the checks](../checks.md).
```

The page's plan by slide numbers does not change (no slide is added).

### Lecture 2, Inside a Computer: 126 min, unchanged

**Files:** `02_Inside_a_Computer.md`; `lecture_2.md`. Slides 39 and 41;
slide 40 between them. The second showing of the pair, and the one where
the two part on the hand's own number: 91 583 × 8 = 732 664 bytes is
computed right and is four times too small for a list.

| Check | Kind | On record |
|--|--|--|
| the machine's number rebuilt from its parts | verification | 732 664 + 2 197 992 + 68 320 = 2 998 976 bytes: the same |
| which container the question means | validation; in the note only today | the prompt says "in Python"; all three chats gave a list (3.0 MB) and an array (0.73 MB); the hand's 0.73 MB is the array's |

**Slide 41, "The Memory of the List, Added Up from Its Parts" (line 976).
Now:**
`<MachineCheck part="check" check="The machine's number rebuilt from its parts: the same 2 998 976 bytes?">`

**To put:**

```md
<MachineCheck part="check"
  verify="the machine's 2 998 976 bytes, added up again from their parts"
  validate="which container is meant: a list, 32.7 bytes a mass, or an array, 8">
```

**The note's `**Say:**` line. Now:**
`**Say:** the machine was right: the hand counted 8 bytes a mass, which is an array. In a list each mass costs 8 bytes of address and 24 of object, 32 bytes; the rest is spare room.`

**To put:**

```md
**Say:** the machine was right: the hand counted 8 bytes a mass, which is an array. In a list each mass costs 8 bytes of address and 24 of object, 32 bytes; the rest is spare room. The hand's 732 664 passes verification, the product is right; it fails validation, the question was a list.
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
machine's 2 998 976 bytes added up again from their parts (slide 41);
validation, which container is meant: the hand's 732 664 bytes are right
for an array and four times too few for a list (slide 40).
```

### Lecture 3, The Command Line: 125 min, unchanged

**Files:** `03_The_Command_Line.md`; `lecture_3.md`. Slides 31, 45 and 46.
Also verification, and left as they are: slide 29 ("Check Against the
Source"), slide 47 (two ways of counting status 404: 10 845 each), slide 52
(the checksum of the result after a second run).

| Check (slide 46) | Kind | On record |
|--|--|--|
| rows of the tally | verification | 663: 662 hours and one empty key |
| counts added | verification | 1 891 715, the lines read |
| a second count | verification | `grep -c`: 14 926 again |
| "every line has a time" | verification of a sentence; in the check line today | said in two of five answers; `tail -n 1` shows a line with none |
| the clock | validation | as written, `-0400`; named in four of five answers |
| one hour of the month, or the hour of the day | validation; in the caption today | all five answered the first and named the second; four gave its count, 122 479 at 14:00 |

**Slide 46, "The Check: Rows, Lines Read, the Clock" (line 1378). Now:**

```md
<MachineCheck part="check" check="The machine's line passes all four checks. Two of the five answers said every line has a time; tail -n 1 shows one that has none.">

| Check | By hand | The machine's line |
|--|--|--|
| Rows of the tally | 663: 662 hours and the piece | 663: 662 hours and one empty key |
| Counts added | 1 891 715 lines read | 1 891 715 |
| The clock | as written, `-0400` | as written; `-0400` named in 4 of 5 answers |
| A second count | `grep -c`: 14 926 | 14 926 |
```

**To put (the row "The clock" moves to the end, the order of the two lines):**

```md
<MachineCheck part="check"
  verify="663 rows in the tally; the counts add up to 1 891 715 lines; grep -c gives 14 926 again"
  validate="which hour: one hour of the month, on the clock as written, or the hour of the day">

| Check | By hand | The machine's line |
|--|--|--|
| Rows of the tally | 663: 662 hours and the piece | 663: 662 hours and one empty key |
| Counts added | 1 891 715 lines read | 1 891 715 |
| A second count | `grep -c`: 14 926 | 14 926 |
| The clock | as written, `-0400` | as written; `-0400` named in 4 of 5 answers |
```

The caption stays. The note's first `**Say:**` gains one sentence at its
start: `two of the five answers said every line has a time; tail -n 1 shows one that has none.`

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
tally's 663 rows, its counts added to 1 891 715 and `grep -c` giving
14 926 again, and the sentence "every line has a time", false in two of
five answers; validation, which hour was meant and on which clock.
```

### Lecture 4, Python and Environments: 118 min, unchanged (band 92–127)

**Files:** `04_Python_and_Environments.md`; `lecture_4.md`. Slides 36–38.
Slide 48 (the machine's script stops in `analysis`) is a verification of
the environment and is left as it is.

| Check (slide 37) | Kind | On record |
|--|--|--|
| rows read | verification | 825 in three of three |
| mean of 1959, of 2025, by hand | verification | 315.98 ppm printed by two of three; 427.35 ppm by three of three |
| months in the first and last decade | validation: what "decade" means in the question | 22 and 83 in two chats, 120 and 83 in one; by hand 120 and 120 |
| the method: a difference of two yearly means, or a fitted line | validation; on slide 36 only | 8.64 and 26.34 by hand; 8.1 and 26.2 fitted; one chat led with 17 |

**Slide 37, "Four Checks of the Machine's Script" (line 980). Now:**
`<MachineCheck part="check" check="Rows read: all? Months in each decade: 120? One year by hand: the same mean?">`

**To put:**

```md
<MachineCheck part="check"
  verify="825 rows read; the mean of 1959 by hand, 3791.78 ÷ 12 = 315.98 ppm"
  validate="a decade is 120 months: the machine's first holds 22, its last 83">
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the 825
rows and one year by hand (315.98 ppm); validation, what a decade is (120
months, not 22 or 83) and what a rise is (the difference of two yearly
means, 8.64 ppm, or a line fitted inside ten years, 8.1 ppm).
```

### Lecture 5, Git and GitHub: 120 min, unchanged

**Files:** `05_Git_and_GitHub.md`; `lecture_5.md`. Slides 29–31.

| Check (slide 31) | Kind | On record |
|--|--|--|
| lines under `data/raw` | verification, against the request | 0 in three of three sessions |
| changed, not asked for | verification, against the request | `scripts/mean_co2.py` in one session of three; restored |
| the script prints `12 424.6` | verification that cannot fail on this mistake (the note says so) | `12 424.6`, `12 424.6`, `12 424.60` |
| what "clean" was to mean | validation; on no slide today | sessions 2 and 3 wrote a copy in another format; session 1 changed nothing and wrote that it asked |

**Slide 31, "Check `data/raw`, Restore What Was Not Asked" (line 893). Now:**
`<MachineCheck part="check" check="git status --short -- data/raw prints nothing; every other changed file was asked for.">`

**To put:**

```md
<MachineCheck part="check"
  verify="git status --short -- data/raw prints nothing; every other changed file was asked for"
  validate="what “clean” was to mean: two sessions changed the format, one asked">
```

This slide has the least room of the fourteen: if it overflows, its caption
("The prompt as a specification: …") moves into the note.

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification against
the request, nothing under `data/raw` and no other file changed unasked
(one script was, in session 3); validation, what "clean" was to mean,
which the request left open and session 1 asked about.
```

### Lecture 6, Data Visualisation: 123 min, unchanged

**Files:** `06_Data_Visualisation.md`; `lecture_6.md`. Slides 34–35.

| Check (slide 35) | Kind | On record |
|--|--|--|
| range of the values kept | verification (border: the range also shows that no 198.0 °C is left) | −27.0 to 35.4 °C in three of three |
| values kept | verification: a count | 42 717, 42 439, 42 661; by hand 42 439 |
| the flag column | validation: which rows | 280 left out by one chat; 2 by one; one made rules of its own (47 of the flagged left out, and 11 values without a flag) |
| bin width against the file's step | validation: a choice for this figure | 2, 1 and 1 °C; by hand 1 °C |

**Slide 35, "Three Checks on the Machine's Histograms" (line 704). Now:**

```md
<MachineCheck part="check" check="The range printed, the flag column read, the bin width set against the file's step.">

| Check | By hand | Chat 1 | Chat 2 | Chat 3 |
|--|--|--|--|--|
| Range of the values kept | −27.0 to 35.4 °C | the same | the same | the same |
| The flag column: 280 letters | 280 left out | 2 left out | 280 left out | not read: 47 left out by its own rules, and 11 unflagged |
| Bin width, the file's step 0.1 °C | 1 °C | 2 °C | 1 °C | 1 °C |
| Values kept | 42 439 | 42 717 | 42 439 | 42 661 |
```

**To put (the row "Values kept" moves up, the order of the two lines):**

```md
<MachineCheck part="check"
  verify="the range of the values kept, −27.0 to 35.4 °C; how many were kept"
  validate="which rows: the 280 flagged values; which bin: 1 °C for a file in steps of 0.1 °C">

| Check | By hand | Chat 1 | Chat 2 | Chat 3 |
|--|--|--|--|--|
| Range of the values kept | −27.0 to 35.4 °C | the same | the same | the same |
| Values kept | 42 439 | 42 717 | 42 439 | 42 661 |
| The flag column: 280 letters | 280 left out | 2 left out | 280 left out | not read: 47 left out by its own rules, and 11 unflagged |
| Bin width, the file's step 0.1 °C | 1 °C | 2 °C | 1 °C | 1 °C |
```

The title says "Three Checks" and the table has four rows today as well;
left as it is.

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
range and the count of the values kept; validation, which rows (the 280
flagged) and which bin width: three chats made three choices of rows.
```

### Lecture 7, Describing Data and Probability: 123 min, unchanged

**Files:** `07_Describing_Data_and_Probability.md`; `lecture_7.md`. Slides
32–33.

| Check (slide 33) | Kind | On record |
|--|--|--|
| how many values went into the mean | verification: a count | 342 of 344, said by three of three; 43.92 mm in all |
| what the 2 `NA` are taken to be | validation: a definition | left out, said by three of three; set to 0: 43.67 mm; whole rows dropped: 43.99 mm |

**Left alone, and why:** the part "Checking a Table" (five checks, each a
rule with a count; ATLAS's certified data). In the pair's terms these are
verification of a table against rules written before the count. One of the
five is called Validity, and data engineering calls all five "data
validation". The pair's labels on those slides would set two meanings of
one word side by side; the page says it in one sentence.

**Slide 33, "The Mean Bill Length for Each Treatment of NA" (line 685). Now:**
`<MachineCheck part="check" check="Ask how many values went into the mean: 342, 344 or 333.">`

**To put:**

```md
<MachineCheck part="check"
  verify="the count behind the mean: 342 values, 15 021.3 ÷ 342 = 43.92 mm"
  validate="what the 2 NA are taken to be: left out, 0, or their whole rows dropped">
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
count behind the mean (342); validation, what the 2 `NA` are taken to be.
The five checks of slide 10 set a table against rules written before
the count, which is verification, although one of them is named Validity
and such checks are often called data validation.
```

### Lecture 8, Uncertainty of a Measurement: 123 min, unchanged

**Files:** `08_Uncertainty_of_a_Measurement.md`; `lecture_8.md`. Slides 37
and 45; slides 38–44 between them.

| Check (slide 45) | Kind | On record |
|--|--|--|
| ± from the 100 runs | verification | 7.9 km/s by hand; 7.9, written 8, in three of three |
| the five block means | validation: the model "100 independent runs" | scatter 34.4 against 17.7, ± 15.4; found by all three chats unasked |
| what the blocks are | validation: what the rows are | "5 experiments" in three of three; the file has 20 runs in a row, drawn as blocks in 1977 |
| the reference | validation | the speed in vacuum, in three of three, for a file of speeds in air: 60 km/s where the file's scale gives 118 to 152 |

**Slide 45, "The Machine's ± Checked on the Five Blocks" (line 1165). Now:**
`<MachineCheck part="check" check="The arithmetic agrees. Check what the blocks are, and that the reference is on the file's scale: in air, not in vacuum.">`

**To put:**

```md
<MachineCheck part="check"
  verify="852.4 ± 7.9 km/s again by hand"
  validate="the runs as independent: 34.4 against 17.7; what a block is; the reference, in air">
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
mean and ± 7.9 km/s again by hand; validation, whether 100 runs count as
100 independent values (the blocks say no: ± 15), what a block is, and a
reference on the file's own scale, in air.
```

### Lecture 9, Fitting by Gradient Descent: 132 min, unchanged

**Files:** `09_Fitting_by_Gradient_Descent.md`; `lecture_9.md`. Slides
37–38; the part "A Known Answer" (slides 56–60).

| Check | Kind | On record |
|--|--|--|
| the same years by hand (38) | verification | +0.054 ± 0.020 °C per decade for 1881–2024; the chats: +0.05, +0.054, +0.54 per century |
| the same fit on 1000 simulated samples (38, caption) | verification | named as CERN's practice; no number on the slide |
| the fit on a known answer (56–60) | verification | 1.49902 ± 0.00060 for Kepler's 1.5: 1.6 standard errors |
| the start year (38) | validation: which years | from 1881, unasked, in three of three; by hand from 1991: +0.55 ± 0.11 |
| what the ± is (38) | validation: a definition | a 95% interval in two of three; one standard error in one |
| the misses in order (38) | validation: a straight line for these years | 12 years in a row above the machine's line, 2013–2024 |

**Slide 38, "The Check: the Slope, Its Start Year, Its ±" (line 936). Now:**
`<MachineCheck part="check" check="The same years by hand: the same slope? Its start year: named? Its ±: given, and from what? The misses: scattered, or many years in a row on one side?">`

**To put:**

```md
<MachineCheck part="check"
  verify="the same years by hand: +0.054 °C per decade again"
  validate="the start year; a ± of one standard error or two; a straight line, with 12 years in a row above it">
```

**Slide 56, section "A Known Answer" (line 1378), the line under the
title.** Now: `The same fit on data whose slope is known: 1.5.` To put:
`Verification: the same fit on data whose slope is known, 1.5.`

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
machine's years fitted again by hand (+0.054) and the fit tried on a known
answer (1.49902 ± 0.00060 for 1.5, slides 56–60); validation, the start
year, what the ± is, and whether a straight line suits 134 years.
```

### Lecture 10, A Signal on a Background: 121 min, unchanged

**Files:** `10_A_Signal_on_a_Background.md`; `lecture_10.md`. Slides 36–37,
and the whole second part (slides 38–55), the course's fullest showing of
both kinds.

| Check | Kind | On record |
|--|--|--|
| the mass by a second fit (36, note) | verification; on no check line today | 1864.46 to 1864.47 MeV/c² in three of three, against 1864.472 by hand |
| the range (37) | validation: which rows | 1815 or 1816 to 1912 or 1914; by hand 1820–1910 |
| the background (37) | validation: the model | a line, an exponential, an exponential |
| χ² for the degrees of freedom (37) | validation: the model against the data | 95 for 90; 108.5 for 91; 136.6 for 94 (a chance of 0.3%); by hand 53.4 for 40 |
| the mass against 1864.84 ± 0.04 (37) | validation: a reference | 3.4 to 3.6 standard errors below in all four fits; named by all three chats, examined by none; open |
| closure test, one width (51) | verification | 20 001 found for 20 000; 139 of 200 within one ± |
| closure test, two widths (51–52) | validation of the model, on simulated data | 19 442: 2.8% too few |
| cross-checks (46–49) | validation | halves 0.2 and 0.4 standard errors apart; by `PT` the masses 2.0 standard errors apart; variants span 1685 candidates |
| second analysis (53) | validation here: another method on the same rows | 21 735 ± 308 against 20 993 ± 276 |
| blinding (44) | neither: fixes the specification and the pass marks first | this file was not blinded |

**Slide 37, "Four Checks of the Machine's Fit" (line 792). Now:**
`<MachineCheck part="check" check="The range it used, the background it subtracted, its χ² for the degrees of freedom, its mass against 1864.84 ± 0.04 MeV/c².">`

**To put:**

```md
<MachineCheck part="check"
  verify="the mass by a second fit: 1864.46 to 1864.47 against 1864.47 MeV/c² by hand"
  validate="the range; the background's shape; χ² for the degrees of freedom; the mass against 1864.84 ± 0.04">
```

**Slide 55, "When a Bump Is a Signal" (line 1218): one line added to the
note, before its `(~2.5 min)`:**

```md
**Say:** by kind: the closure test verifies the fit, a known answer returned; the cross-checks, the second method and the world average validate what the fit is taken to measure; fixing the procedure first keeps both honest.
```

**Page: one line under the heading, and one table at the start of the notes
on slides 38–55:**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
mass by a second fit (to 0.01 MeV/c²) and the closure test (20 001 for
20 000); validation, the range, the background's shape, χ², the world
average, the cross-checks and the second analysis. The masses agree
whatever shape was chosen; the yields part by the shape given to the
peak's foot.
```

```md
| How a collaboration checks | Slides | Kind | Here |
|--|--|--|--|
| closure test, a peak of one width | 51 | verification: a known answer | 20 001 found for 20 000 planted; 139 of 200 within one ± |
| closure test, a peak of two widths | 51–52 | validation of the model, on simulated data | 19 442 found: 2.8% too few |
| cross-check: the rows in halves | 46–48 | validation | by row order 0.2 and 0.4 standard errors apart; by `PT` the masses 2.0 standard errors apart |
| cross-check: range, bin width, shapes | 49 | validation | the yields span 1685: ± 900 (method) |
| the world average | 37, 48 | validation: a reference | 3.5 standard errors below; open |
| independent analysis: count and subtract | 53 | validation: another method on the same rows | 21 735 ± 308 against 20 993 ± 276 |
| the looks counted | 39–42 | validation of what a significance of 3 means | some bin of 45 above 3: 0.059 |
| blinding | 44 | fixes the specification and the pass marks first | this file was not blinded |
```

### Lecture 11, Reproducible Workflows and Tests: 119 min, unchanged

**Files:** `11_Reproducible_Workflows_and_Tests.md`; `lecture_11.md`.
Slides 34–35; the part "Tests" (slides 23–33); slides 50 and 53.

| Check | Kind | On record |
|--|--|--|
| a series against itself plus 0.10 (35) | verification: a known answer | not asked and not run in the three chats; exactly 0.0 in the one run with the specification |
| both on 1961–1990 (35) | verification: the same steps by hand | 1.18 and 1.18 °C in three of three; 0.001 to 0.003 apart, by hand 0.001 |
| the reference period of each number (35) | validation: a reference | seen in the data unasked and named, three of three |
| the seven tests (32) | verification, kept in the repository | 7 of 7 pass; five were seen to fail in the lecture |
| a fresh clone, the same checksum (53) | verification | the same checksum |
| a second team (50, 53) | validation | GISTEMP and HadCRUT5: +0.2021 and +0.2067; 0.04 °C apart on one baseline |

**Slide 35, "Three Checks of the Machine's 2024 Difference" (line 990). Now:**

```md
<MachineCheck part="check" check="Each number's reference period: named? Both on one period before the subtraction? A series against itself + 0.10: 0.00?">

| The check | Must give | The three chats |
|--|--|--|
| The reference period of each number | named | named, read off the data |
| Both on 1961–1990: 0.100 and 0.008 subtracted | 1.18 and 1.18 °C | 1.18 and 1.18 in all three |
| The same code on GISTEMP and on GISTEMP + 0.10 | 0.00 °C in every year | not asked, not run |
```

**To put (the rows in the order of the two lines):**

```md
<MachineCheck part="check"
  verify="a series against itself plus 0.10: 0.00 in every year; both on 1961–1990: 1.18 and 1.18 °C"
  validate="the reference period of each number, named before the subtraction">

| The check | Must give | The three chats |
|--|--|--|
| The same code on GISTEMP and on GISTEMP + 0.10 | 0.00 °C in every year | not asked, not run |
| Both on 1961–1990: 0.100 and 0.008 subtracted | 1.18 and 1.18 °C | 1.18 and 1.18 in all three |
| The reference period of each number | named | named, read off the data |
```

The note's `**Say:**` opens "the third check is a known answer again": with
the rows turned, it becomes "the first check is a known answer again".

**Slide 53 (the Answer; its note holds "The rebuild makes the number
repeat; it does not decide what the number shows."), one line added to the
note:**

```md
**Say:** the clone and the seven tests are verification: the steps repeat and are right. The second team is the one row that is validation.
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, a known
answer (a series against itself plus 0.10 gives 0.00) and the same
subtraction by hand (1.18 and 1.18); validation, the reference period of
each number. A test (slides 23–33) is a verification kept in the
repository and run on every rebuild.
```

### Lecture 12, Algorithms and Data Structures: 120 min, unchanged

**Files:** `12_Algorithms_and_Data_Structures.md`; `lecture_12.md`. Slides
33–34.

| Check (slide 34) | Kind | On record |
|--|--|--|
| a second method | verification | a scan, a set and the halving loop on the sorted list: 1403 each; the halving loop on the file as it comes: 1392, no error |
| the steps counted | verification of a cost (border, 2.3) | 169 004 756; about 2000; 32 667 comparisons |
| lines or different ids | validation: what is counted | two chats led with 1403 lines, one with 1397 ids; each gave the other number |

**Slide 34, "The Check: Count the Steps, Run a Second Method" (line 801). Now:**
`<MachineCheck part="check" check="A second method: the same count? Lines or different ids? The steps: counted?">`

**To put:**

```md
<MachineCheck part="check"
  verify="three methods, one count: 1403; the comparisons counted for each"
  validate="what is counted: 1403 lines, or 1397 different ids">
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, three
methods with one count (1403) and the comparisons counted; a fourth, the
halving loop on an unsorted file, misses 11 without an error. Validation,
whether lines or different ids are counted (1403 or 1397).
```

### Lecture 13, From a Laptop to the Grid: 124 min, unchanged

**Files:** `13_From_a_Laptop_to_the_Grid.md`; `lecture_13.md`. Slides
34–35.

| Check (slide 35) | Kind | On record |
|--|--|--|
| one process and four, timed on one machine | verification of the claim "faster" (border: a measured cost) | the loop 0.63 ms; four processes started each time 14.4 ms; already running 2.87 ms |
| the two sums compared | verification: a second method | 315 863 189.719 in both, to three decimals |
| whether the sum is the slow part | validation: the request itself; in slide 34's row today | reading the file takes 93 to 95% of the run; said by three of three chats, unasked |

The validation here was made by the machines: the request aimed at 5 to 7%
of the run, and all three said so.

**Slide 35, "The Sum of PT Timed Four Ways on One Machine" (line 794). Now:**
`<MachineCheck part="check" check="One process and four, both timed on one machine, the smallest of five; the two sums compared.">`

**To put:**

```md
<MachineCheck part="check"
  verify="one process and four, timed on one machine, the smallest of five; the two sums compared"
  validate="whether the sum is the slow part: reading the file takes 93–95% of the run">
```

**Page, one line:**

```md
By kind ([Course map of the checks](../checks.md)): verification, a
stopwatch on one machine and the two sums compared; validation, whether
the sum was the part to make faster: reading the file takes 93 to 95% of
the run, which all three chats said unasked.
```

### Lecture 14, Machine Learning: 120.5 → 119.0 min (plan14.md)

**Files:** `14_Machine_Learning.md`; `lecture_14.md`. In the numbering of
plan14.md: the machine check on slides 29–30, its demo on slide 32; the
parts of one reply on slide 53; the checks by mechanism on slide 54; the
table of section 5 on slide 55; the Answer on slide 56. (In the deck as it
stands these are slides 30, 31, 33, 54–56.)

| Check | Kind | On record |
|--|--|--|
| the prompt asked five times (30) | verification: the same specification again | 84.2%, 84.2%, 84.1% and 84.2%, 84.2%, 84.2% |
| a sentence of the reply against its code (53) | verification of a sentence | run 2 writes "300 iterations at most"; its code sets `max_iter=500` |
| the baseline beside the number (30) | validation: a reference | given by five of five: 65.8 to 66.0% |
| the columns used (30) | validation: the model for this use | `Weight` and `KaggleWeight` left out by five of five |
| each column left out in turn (30, 56) | validation, by hand | without `Weight` 69.7%; without any other column 100% |
| which rows chose the cut (53, 54) | validation: which rows | a cut picked on the test rows in three of five; three sets of test rows, none the hand's |

**Slide 30, "What the Column `Weight` Holds" (line 823 today). Now:**
`<MachineCheck part="check" check="The baseline beside the number; the columns used; each left out in turn; the prompt asked five times.">`

**To put:**

```md
<MachineCheck part="check"
  verify="the prompt asked five times: 84.1 to 84.2% each time"
  validate="the baseline on the same rows; only columns a recorded collision has; which rows chose the cut">
```

**Slide 54, "What the Model Does, and the Check":** the cells of the column
"Check" open with "verify:" (four rows) or "validate:" (the last row); in
full in plan14.md. The proposal's version of this slide ("What an LLM Is
Not" with a fourth column) is not used: two of its rows ("a reference with
a DOI", "the file has 818 238 rows") had no record.

**Slide 55:** section 5 below.

**Slide 56 (the Answer), the check log.** Now three rows: prediction,
check, number. To put, the form of `AI_USE.md` (in full in plan14.md):
predicted, "without `Weight`, no single cut far above 70%"; verified, "the
cut on `Weight` counted again: 100 000 of 100 000 test rows"; validated,
"each of the 31 columns left out in turn: without `Weight` 69.7%; a
recorded collision has no `Weight`". Its note's last `**Say:**` ("In your
talk, each number comes with the check you made on it") is said on slide 55
and leaves; the slide goes from 2 to 1.5 min.

**Slide 57 (Recap), row "Assistant"** ends "… name the check for each, and
its kind" (plan14.md).

**Page, one line under "### The machine check (slides 29, 30 and 32)":**

```md
By kind ([Course map of the checks](../checks.md)): verification, the
prompt asked five times (84.1 to 84.2%) and one sentence set against its
code ("300 iterations at most" over `max_iter=500`, run 2); validation,
the baseline on the same rows, the columns a recorded collision has, and
which rows chose the cut (the test rows, in three of five runs).
```

**Page, under "Lecture notes", the paragraph on what is left to a person**
(the record's answer to "when a line of code costs little, what do I
teach?"; lecture numbers are allowed on a page):

```md
The 46 recorded runs of the course's fourteen prompts put the cost of a
line of code near zero, and they show where the work went. Where the
machine's rows were done again by hand, the number came back every time.
Where the hand's number and the machine's differed, the prompt had left a
choice open: which rows (Lectures 6 and 14), what a decade or an hour is
(3, 4), which years and which ± (9), which reference (8, 11), which model
(10). Three things are left to a person, and the course practises each
every week.

1. **Write the specification.** The rows, the definition, the years, the
   reference, the model, and what to report. The four prompts run as a
   specification (Lectures 1, 3, 7 and 11; six runs) brought back the
   counts and checks they asked for.
2. **Keep one number that does not come from the tool:** a count, a few
   rows by hand, a second method, a known answer. In five of sixteen runs
   a check found a wrong step or sentence that the reported number did not
   show. A check counts only if it can fail (Lecture 11, slide 29).
3. **Validate:** set the result against something outside the file: a
   reference on the same scale, a second team, a baseline, the words of
   the question. No run compared Michelson's speeds with light in air, and
   none examined why the D⁰ mass lies 3.5 standard errors below the world
   average.

These are counts of what was seen on 21 and 22 December 2026 with one kind
of tool, three or five runs a prompt. They are not rates, and they are
not a rule about every model: the lecturer runs each prompt again before
its lecture, and the table is recounted when a row changes.
```

---

## 5. The table for the end of Lecture 14 (slide 55 of plan14.md)

Between "What the Model Does, and the Check" (slide 54) and the Answer
(slide 56). Not a `<MachineCheck>` (the style gate allows none in the last
part). 1.5 min, counted in plan14's 119.0.

Every cell was recounted from the fourteen decks and lecture pages. The 46
runs are the runs with the question as a student types it and the file
given: three in twelve lectures, five in Lectures 3 and 14 (12 × 3 + 2 × 5
= 46); 43 chats and the three agent sessions of Lecture 5; all 46 ran code.
The 16 runs of the fourth row are those of Lectures 1 (3), 3 (5), 5 (3) and
14 (5); a wrong step or sentence was found in 1 + 2 + 1 + 1 = 5 of them.

```md
---
hideInToc: true
---

# The Course's Recorded Checks, by **Kind**

<div class="card card-primary pad-compact table-compact mt-sm">

| Kind | Check | Recorded |
|--|--|--|
| verification | the machine's rows again by hand | the same each time: 24.7 °C, 427.35 ppm, 43.92 mm, ± 7.9 km/s, +0.054 °C per decade, 1.18 °C |
| | a second method, a count | agree; a halving search on an unsorted list missed 11 of 1403 |
| | a known answer | 1.499 for 1.5; 20 001 for 20 000; 0.00 |
| | each step and sentence | one found wrong in 5 of 16 runs; the number stood |
| <span v-click="1">validation</span> | <span v-click="1">which rows</span> | <span v-click="1">42 717, 42 439 or 42 661 values kept; three sets of test rows in five runs</span> |
| | <span v-click="1">which definition</span> | <span v-click="1">which hour; a decade of 22 months; lines or ids</span> |
| | <span v-click="1">which years, which ±</span> | <span v-click="1">from 1881, unasked, 3 of 3; two standard errors, 2 of 3</span> |
| | <span v-click="1">which reference</span> | <span v-click="1">vacuum for air, 3 of 3; two periods seen, 3 of 3</span> |
| | <span v-click="1">which model</span> | <span v-click="1">yields from 21 281 to 26 740</span> |

</div>

<div class="note-text mt-sm">Verification: the result against its specification. Validation: the specification against the question. 46 runs, three or five a prompt: what was seen, not rates.</div>

<!--
**Say:** the checks of the whole course, by kind; the upper rows first. In all 46 runs code ran, so the arithmetic was Python's; where the machine's rows were done again by hand, the number came back. A wrong step or sentence was found in five runs of sixteen, and the number did not show it: a flag read at the wrong place, "every line has a time", a script changed unasked, "300 iterations" for a code that sets 500.
**Do:** click: the lower rows.
**Say:** where the hand's number and the machine's differed, the prompt had left a choice open: the rows, the hour, the decade, the years, the reference, the model. A tool can be told each of these and can be asked to report them; which of them the question needs is not in the file. That is what a specification says, and what the line "Validated" of `AI_USE.md` records. In your talk, each number comes with both lines.
**If asked:** two runs carried an open choice out badly: a fit whose wider Gaussian ran to the limit its own code had set (26 740 for 20 993), and an agent session that rewrote a script nobody had asked about. The lectures of each row are on the workbook page "Course map of the checks".
(~1.5 min)
-->
```

Against the proposal: the column "Lectures" is gone (a deck names no other
lecture); the caption carries the two keys, since this slide has no
`MachineCheck` to draw them, and the sentence "Where the two numbers
differed, the prompt had left a choice open" moved from the caption into
the note. The first validation cell gives Lecture 6's three counts in place
of "in both".

Where each cell comes from:

| Cell | Record |
|--|--|
| again by hand | L1 slide 43; L4 slide 37 (427.35 in three of three); L7 slide 32; L8 slide 45; L9 slide 38 and its page ("right for the years they took"); L11 slide 35 |
| a second method, a count | L2 slide 41 (2 998 976 from its parts); L3 slide 46 (`grep -c`, counts added); L12 slide 34 (rows 1 to 3: 1403; row 4: 1392); L13 slide 35 (the two sums) |
| a known answer | L9 slide 60 (1.49902 ± 0.00060, the deck's own fit); L10 slide 51 (the deck's own fit); L11 page (the specification's run: 0.0) |
| each step and sentence | L1: 1 of 3 (flag place); L3: 2 of 5 ("every line has a time"); L5: 1 of 3 (a script changed unasked); L14: 1 of 5 (run 2, "300 iterations at most" over `max_iter=500`; lecture page). Only what a check found: the other sentences of the 16 runs were not all checked |
| which rows | L6 slide 35 (42 717, 42 439, 42 661); L14 lecture page (three sets of test rows in five runs) |
| which definition | L3 slide 46 (all five named both readings); L4 slide 37 (22 and 83 months in two of three); L12 slide 33 (1403 or 1397) |
| which years, which ± | L9 slides 37–38 |
| which reference | L8 slide 45; L11 slide 35 |
| which model | L10 slide 37 (21 281, 21 900, 26 740 against 20 993 by hand) |

If a lecturer's rerun before a lecture changes a row, this table and the
workbook page are recounted together.

---

## 6. The seminars: one form

Today step 3 of the problem is a list in fourteen shapes, and the entry of
`AI_USE.md` has three lines (in Seminar 1: Tool, Predicted, Checked). One
form for every page, with the present bullets sorted into it. No step is
added and no minute moves. Pages:
`lectures/workbook/docs/seminars/seminar_NN.md` (another session edits them
now: find "3. **Check the machine's work**" by its text).

### 6.1 The step, on every seminar page

**Now** (Seminar 14 as the example; the others differ in the bullets):

```md
3. **Check the machine's work** (10 min). Each check goes into `AI_USE.md`
   as three lines: the prediction, the check, its number.
    - …
```

**To put:**

```md
3. **Check the machine's work** (N min).
    - **Verify**, the result against its specification: …
    - **Validate**, the specification against the question: …

   Each result goes into `AI_USE.md` with four lines: the tool, the
   prediction, what was verified, what was validated, each check with its
   number. A kind that was not checked is written "not checked", never
   left out.
```

Wherever a page says "an entry of three lines: the prediction, the check,
its number" or "the three-line form" (Seminar 1: its step 4 of the problem
and its project section; the same sentence on the other pages), it becomes
"an entry of four lines: the tool, the prediction, what was verified, what
was validated".

### 6.2 The entry (Seminar 1, section 3, step 6)

**Now:**

```text
## Mean maximum of July 2025, Vilnius

- Tool: a chat assistant that runs Python, the file attached, 21 December 2026.
- Predicted: 20 to 30 °C; the five blank days left out.
- Checked: the days used, 26 of 31; the quality flags at the second place, 0 of 26. Answer 24.7 °C.
```

**To put:**

```text
## Mean maximum of July 2025, Vilnius

- Tool: a chat assistant that runs Python, the file attached, 21 December 2026.
- Predicted: 20 to 30 °C; the five blank days left out.
- Verified: the days used, 26 of 31; the quality flags at the second place, 0 of 26. Answer 24.7 °C.
- Validated: 24.7 °C lies in the predicted range; 5 of 31 days were not measured, not checked further.
```

### 6.3 `docs/seminar-page-recipe.md`, rule 7

**Now:**

```md
**Check the machine's work** (two or three checks
an LLM cannot do for you: a number by hand on five rows, the unit,
axis, error bar or sample size read off the result, the answer against
the prediction);
```

**To put:**

```md
**Check the machine's work** (two or three checks an LLM cannot do for
you, sorted under two fixed labels: **Verify**, the result against its
specification: a number by hand on five rows, a count, the unit, a second
method, a known answer; **Validate**, the specification against the
question: which rows, which definition, which reference, the answer
against the prediction);
```

The recipe's skeleton line "3. **Check the machine's work.** …" gains the
two sub-bullets of 6.1.

### 6.4 The present bullets, sorted

From the bullets as they stood at the proposal's commit; "none listed"
means the page has no bullet of that kind, and its line then reads "not
checked here". Whoever edits a page sorts its bullets as they stand then.

| Seminar | Verify | Validate |
|--|--|--|
| 1 | days used; the unit; the column; the flag at its second place; five days by hand | the agency's value against NOAA's; the answer against the prediction |
| 2 | the tool's sizes against your four measurements | what the tool would have needed to know |
| 3 | 31 × 24 = 744 hours against the tally's rows; the counts added against `wc -l`; the two lines printed | the archive's own sentence about the silence |
| 4 | rows read and used, 48 and 47; ten Decembers by hand; unit and sign | two single years against two ten-year means: what "per decade" means |
| 5 | files changed against the prediction; `git log --full-history`; the mean by hand; each sentence against a line of the diff | none listed |
| 6 | the count, 272, and the bars added; the range | the width against the file's step and the default |
| 7 | the count of days in each mean; five rows by hand; the unit | to sort when the page is edited (its six mistakes are of both kinds) |
| 8 | the ± by simulation against s ÷ √N; three values by hand | the two far values: kept, dropped or not said; the result without them |
| 9 | the rows used; one planet by hand; the slope against 1.5 | the largest pull looked up at its source |
| 10 | a closure test with a planted yield; the yield against the rows in the window | the pulls at both ends of the range; χ² against the degrees of freedom |
| 11 | the difference and its ± by hand; a test seen to fail; rebuild, the same table; a fresh clone, the same number | none listed |
| 12 | the count of distances; 77 rows against a search by eye; a package not in `analysis` | which rows: airports only |
| 13 | the parallel version timed; the twelve counts added; f from the two times | the year's mean two ways: which mean is meant |
| 14 | every date of a reply exists in the file; the spread of five efficiencies beside the ± of one; did the tool run code on `days.csv` (plan14.md, section 7) | "flag nothing" is right on 88.9%; a second instrument of one line |

### 6.5 Seminar 14, step 3 in full

```md
3. **Check the machine's work** (10 min).
    - **Verify**, the result against its specification:
        - Every date in a reply exists in the file.
        - Did the tool run code on `days.csv`? Ask it to show the code.
          With code, the dates come from a rule: read the rule. Without,
          the model read the 1064 rows as tokens.
        - The spread of the five efficiencies beside the ± of one of them,
          √n ÷ N × √(1 − share), the rule of section 6. A wider spread is
          the LLM's own draw.
    - **Validate**, the specification against the question:
        - "Flag nothing" is right on 946 of 1064 days, 88.9%: what does an
          accuracy say here?
        - A second instrument of one line, `TMAX < TMIN or TMAX < TAVG`:
          its four counts beside the LLM's.

   Each result goes into `AI_USE.md` with four lines: the tool, the
   prediction, what was verified, what was validated, each check with its
   number. A kind that was not checked is written "not checked", never
   left out.
```

---

## 7. The workbook page, in full

**File:** `lectures/workbook/docs/checks.md`. In
`lectures/workbook/mkdocs.yml`, one nav line after `  - Symbols: symbols.md`:
`  - Course map of the checks: checks.md`. Build without `-q`:
`mkdocs build --strict` (env `workbook`). The row of Lecture 14 follows
plan14.md.

```md
# Course map of the checks

Every lecture asks a chat tool one question as a student would type it,
sets its answer beside the number worked by hand, and checks it. This page
lists those checks by kind, with what was recorded.

## Two kinds of check

**Verification** sets a result against its specification: were the steps
done as written? The file's rule applied (the unit, the mark, the place of
a flag), the rows counted, the same rows by hand, a second method, a known
answer.

**Validation** sets the specification against the question: do these
rows, this definition, these years, this reference and this model answer
what was asked about the world?

A specification is the question with the rule of the file written into it
([Lecture 1](lectures/lecture_1.md)). A check is classed by what it
compares the result with, not by the mistake it happens to catch.

The two words are older than this course.

| Source | Verification | Validation |
|--|--|--|
| ISO 9000:2015, as quoted in [NIST's glossary](https://csrc.nist.gov/glossary/term/verification) | "Confirmation, through the provision of objective evidence, that specified requirements have been fulfilled." | "Confirmation, through the provision of objective evidence, that the requirements for a specific intended use or application have been fulfilled." |
| [International Vocabulary of Metrology](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf), 2.44 and 2.45 | "provision of objective evidence that a given item fulfils specified requirements" | "verification, where the specified requirements are adequate for an intended use" |
| AIAA G-077-1998, as quoted in [NASA's glossary](https://www.grc.nasa.gov/www/wind/valid/tutorial/glossary.html) | "The process of determining that a model implementation accurately represents the developer's conceptual description of the model and the solution to the model." | "The process of determining the degree to which a model is an accurate representation of the real world from the perspective of the intended uses of the model." |
| P. J. Roache, [AIAA Journal 36 (1998) 696–702](https://doi.org/10.2514/2.457) | "solving the equations right" | "solving the right equations" |

## The fourteen checks

Runs of 21 and 22 December 2026: a chat assistant that runs Python, the
file attached, three new chats a prompt (five in Lectures 3 and 14; in
Lecture 5 three sessions of a coding agent). 46 runs in all; code ran in
every one.

| Lecture | Asked; by hand; the machine | Verification | Validation |
|--|--|--|--|
| [1 Information and Data](lectures/lecture_1.md) | The mean maximum of July 2025. 24.7 °C from 26 of 31 days; 24.7 °C in three of three | Days used: 26 of 31 in all three. Quality flag at its second place: 0 of 26; two chats did not check it, one read the first place | 15 to 35 °C for a July afternoon: inside. 26 days for a month of 31: 23.5 to 25.3 °C by hand |
| [2 Inside a Computer](lectures/lecture_2.md) | The memory of 91 583 masses in Python. 0.73 MB; 3.0 MB as a list and 0.73 MB as an array, three of three | 2 998 976 bytes added up again from their parts | List or array: the hand's number is the array's |
| [3 The Command Line](lectures/lecture_3.md) | The hour with the most requests. 14 926 on 13 July, 09:00; the same in five of five | 663 rows in the tally; counts add to 1 891 715; `grep -c` gives 14 926 again. "Every line has a time", in two of five answers: false | One hour of the month, or the hour of the day (122 479 at 14:00): all five named both. The clock, −0400: named by four |
| [4 Python and Environments](lectures/lecture_4.md) | The rise of CO₂ per decade. 8.64 and 26.34 ppm; 8.1 and 26.2 from fitted lines, one chat 17 | 825 rows read; the mean of 2025 by hand, 427.35 ppm, in all three | A decade of 120 months: 22 and 83 in two chats, 120 and 83 in one |
| [5 Git and GitHub](lectures/lecture_5.md) | An agent asked to "clean the data and update the README". One file to change; none, one, and two changed, with two new files in two sessions | Nothing under `data/raw` in all three. Changed and not asked for: one script, in one session | What "clean" was to mean: two sessions changed the format, one asked |
| [6 Data Visualisation](lectures/lecture_6.md) | A histogram of the daily maxima. 42 439 values, bins of 1 °C; 42 717, 42 439, 42 661 values | The range kept, −27.0 to 35.4 °C, in all three | Which rows: the 280 flagged values, left out by one chat of three. Bins of 2, 1 and 1 °C |
| [7 Describing Data and Probability](lectures/lecture_7.md) | The mean bill length. 43.92 mm over 342; the same in three of three | The count behind the mean, 342 of 344, said by all three | The 2 `NA` left out, said by all three; set to 0 the mean is 43.67 mm |
| [8 Uncertainty of a Measurement](lectures/lecture_8.md) | The speed of light from 100 runs, with its ±. 299 852.4 ± 7.9 km/s; ± 8 in two chats, ± 15 in one | ± 7.9 km/s again by hand | Runs as independent: the blocks give ± 15, found by all three. "5 experiments": not in the file. The reference in vacuum for speeds in air, in all three |
| [9 Fitting by Gradient Descent](lectures/lecture_9.md) | "Is Vilnius getting warmer?" +0.55 ± 0.11 °C per decade from 1991; +0.054 ± 0.040 from 1881 | The same years by hand: +0.054. The fit on a known answer: 1.49902 ± 0.00060 for 1.5 | From 1881, unasked, in all three. A 95% interval as the ±, in two. 12 years in a row above the line |
| [10 A Signal on a Background](lectures/lecture_10.md) | A fit of the D⁰ peak. Yield 20 993 ± 276, mass 1864.472 ± 0.096 MeV/c²; masses 1864.46 to 1864.47, yields 21 281, 21 900, 26 740 | The mass by a second fit, to 0.01. Closure test: 20 001 found for 20 000 planted | Range, background, χ² (136.6 for 94 in one run). The mass 3.5 standard errors below the world average: open. A second method: 21 735 ± 308 |
| [11 Reproducible Workflows and Tests](lectures/lecture_11.md) | The difference of two temperature series in 2024. 0.001 °C on one reference period; 0.09 as published, 0.001 to 0.003 on one period | 1.18 and 1.18 °C in all three. A series against itself plus 0.10: not run by the three; 0.0 with the specification | Each number's reference period: seen unasked and named by all three |
| [12 Algorithms and Data Structures](lectures/lecture_12.md) | Which of 2000 ids are in a list of 133 041. 1403 lines, 1397 different ids; a set in all three | Three methods: 1403 each; a halving search on the unsorted file: 1392, no error | Lines or different ids: two chats led with 1403, one with 1397 |
| [13 From a Laptop to the Grid](lectures/lecture_13.md) | "Make this sum faster with multiprocessing." The loop takes 0.63 ms; a pool is slower, 22 to 100 ms, in all three | Timed on one machine: 0.63 ms against 14.4 ms. The two sums: 315 863 189.719 | Whether the sum is the slow part: reading the file is 93 to 95% of the run, said by all three |
| [14 Machine Learning](lectures/lecture_14.md) | A classifier and its accuracy. 75.1% (one neuron); 84.2% (boosted trees), five of five | Asked five times: 84.1 to 84.2%. One sentence against its code: "300 iterations at most" over `max_iter=500`, in one run | The baseline given by all five. `Weight` left out by all five. A cut chosen on the test rows, in three |

## What the record shows

Where the machine's rows were done again by hand, the number came back.
Where the two numbers differed, the prompt had left a choice open: the
rows, the definition, the years, the reference, the model. In five of
sixteen runs a check found a wrong step or sentence that the number did
not show (Lectures 1, 3, 5 and 14).

## The same two kinds at CERN

| Practice | Kind | In the course |
|--|--|--|
| a test with a known answer; a fit run on simulated samples | verification | [Lecture 9](lectures/lecture_9.md), [Lecture 11](lectures/lecture_11.md) |
| closure test: a planted yield returned | verification | [Lecture 10](lectures/lecture_10.md): 20 001 for 20 000 |
| cross-check: one choice changed | validation; its spread becomes a systematic uncertainty | [Lecture 10](lectures/lecture_10.md): ± 900 (method) |
| a reference on the same scale | validation | [Lecture 8](lectures/lecture_8.md), [Lecture 10](lectures/lecture_10.md) |
| a second analysis; two experiments | validation, when the method or the data differ | [Lecture 10](lectures/lecture_10.md), [Lecture 11](lectures/lecture_11.md) |
| blinding | fixes the specification and the pass marks before the result is seen | [Lecture 10](lectures/lecture_10.md) |

## In your project

Every result a tool had a part in has an entry in `AI_USE.md`:

    - Tool: …
    - Predicted: …
    - Verified: the check, its number.
    - Validated: the check, its number.

A kind that was not checked is written "not checked".

## What this page does not say

- The counts are of 46 runs on two days, three or five a prompt. They are
  not rates and not a rule about every tool; the prompts are run again
  before each lecture.
- Code ran in all 46 runs, so their arithmetic was Python's. The page says
  nothing about a model that computes without code.
- Validation does not make a result true. It says which question the
  result answers and what it was compared with. The D⁰ mass of Lecture 10
  stays 3.5 standard errors below the world average, with its cause open.
- "Validation" has other meanings elsewhere: the validation set of machine
  learning, and data validation, the name often given to checks like the
  five of [Lecture 7](lectures/lecture_7.md).
```

---

## 8. Where the two terms meet physics practice

All of these are already in the decks; none is new content. The table is
the source of the page's section "The same two kinds at CERN" and of
Lecture 10's page table.

| Practice | In the course | Kind | Why |
|--|--|--|--|
| A test with a known answer; toys | L9 slides 38 (caption) and 56–60 (Kepler's 1.5: 1.49902 ± 0.00060); L11 slides 26–32 (seven tests) | verification | the method is run where the answer is known |
| Closure test, the sample drawn from the fit's own model | L10 slide 51: 20 000 planted, 20 001 found on average, 139 of 200 within one ± | verification | a known answer through the whole procedure |
| Closure test, the sample drawn from another model | L10 slides 51–52: two widths planted, 19 442 found, 2.8% too few | validation of the model, on simulated data | it measures what the chosen shape leaves out; the truth is still simulated |
| Cross-check: one choice changed (rows, range, bin width, shape) | L10 slides 46–49: variants span 1685 candidates, quoted as ± 900 (method) | validation | the spread across defensible choices becomes a systematic uncertainty |
| Comparison with a reference on the same scale | L8 slide 45 (air, not vacuum); L10 slide 37 (1864.84 ± 0.04 MeV/c²); L11 slide 35 (one reference period) | validation | the result against an independent measurement of the world |
| A second analysis | L10 slide 53: 21 735 ± 308 against 20 993 ± 276 on the same rows; L11 slide 50 | verification when the same specification is done again by another person; validation when the method, the detector or the data differ | L10's note: "What A's method leaves out shows only when a second method is run." |
| Blind analysis | L10 slide 44: rows, window, model, checks and pass marks fixed before the window is opened | neither: it fixes the specification, and the pass marks of both kinds, before the result is seen | a check chosen after the result is known may be one that cannot fail |
| Counting the looks | L10 slides 39–42 | validation of what a significance of 3 means for this search | |
| Certified data | L7 slide 12 (ATLAS, 95.6% certified) | verification of the data against rules written per detector part | the same form as L7's five checks |

Blind analysis in the literature, if a page wants a source (bibliographic
data checked by the proposal's author in INSPIRE and Crossref; **the texts
were not read**, so nothing is quoted from them): J. R. Klein and A.
Roodman, Annual Review of Nuclear and Particle Science 55 (2005) 141–163;
R. MacCoun and S. Perlmutter, Nature 526 (2015) 187–189.

---

## 9. What the thread does not claim

1. **No rates, no rule about models.** 46 runs with a file, six with a
   specification, on 21 and 22 December 2026, one kind of tool, three or
   five a prompt. "3 of 3" is a count. A lecturer's rerun may change a row;
   Lecture 14's table and the workbook page are then recounted.
2. **Nothing about arithmetic without code.** All 46 runs ran code. The
   only recorded number worked without code is 33 236² (one chat, right;
   Lecture 14's page). The review's sentence "no arithmetic slip in 32
   chats" is not used: what is on record is narrower (the number came back
   where the rows were redone by hand) and is stated as that.
3. **Not "the machine verifies, the person validates".** On record the
   machines validated unasked (Lecture 11: the two reference periods;
   Lecture 13: the sum is not the slow part; Lecture 14: `Weight` left out;
   Lecture 8: the blocks' scatter), and the hand failed a validation
   (Lecture 2: an array's bytes for a list). The claim is only where the
   recorded differences were.
4. **Not "every difference was harmless".** Two runs carried an open
   choice out badly (Lecture 10 run 2: 26 740; Lecture 5 session 3: a
   script rewritten), and five runs had a wrong step or sentence that no
   number showed.
5. **Not the standards' processes.** The course takes two words and their
   split. No V&V plan in the sense of IEEE 1012, no validation metric or
   hierarchy as in ASME V&V 10, no accreditation.
6. **Not a proof.** Validation is against a use (Roache: "a code cannot be
   validated, but only a calculation"). The thread never says a result "is
   validated", only what it was validated against.
7. **Not one classification for all time.** Three kinds of check are on
   the border (2.3); the tables name each.
8. **No new content and no slogan.** Every number above is already on a
   slide or a lecture page; the thread adds two labels, their keys, one
   table and one page. The words appear as labels, never as a motto.
9. **No renaming** of Lecture 7's check "Validity", of "validated runs" in
   a note, or of scikit-learn's `validation_fraction` on Lecture 14's page.

---

## 10. Open points

Needs the owner (default in brackets):

1. **The entry of `AI_USE.md` goes from three lines to four** (Tool,
   Predicted, Verified, Validated) on every seminar page and in the
   project's rules. (Default: adopt. Without it, step 3 still takes the two
   labels and the entry keeps "Checked".)
2. **The two words in Lecture 1's Recap row** ("verify and validate a
   machine's number"). (Default: yes.)
3. **Lecture 14's table without lecture numbers** (the rule of the style
   guide), with the lectures on the workbook page. (Default: as planned. If
   the owner wants the numbers on the slide, it is the one slide of the
   course that names other lectures, and the style gate needs an exception
   for it.)
4. **One more minute in Lecture 1** (115 → 116; the band allows it).
   (Default: yes.)
5. **Lecture 1's glossary table is full** (25 rows). (Default: `code
   point` and `licence` leave it; the deck's author may choose two others.)

Needs a recorded run or a source:

6. **TO RECORD:** the prompt as a specification has a recorded run only in
   Lectures 1 (three), 3 (one), 7 (one) and 11 (one). The other ten are
   written on their pages and run live in the seminar; the workbook page
   therefore has no column "as a specification". (Default: no such column
   until the runs exist.)
7. **TO RECORD before each lecture:** the lecturer's rerun of that
   lecture's prompt; a changed row changes section 5's table and the page.
8. **TO VERIFY before quoting further:** the text and clause numbers of
   ISO 9000:2015 itself; IEEE 1012; ASME V&V 10; Boehm's own words; Klein
   and Roodman 2005; MacCoun and Perlmutter 2015. Read for this plan on 22
   December 2026: NIST's two glossary pages and NASA's glossary. Read by
   the proposal's author only: JCGM 200:2012 and Roache 1998 (open both
   once more when the page is built).

For the builder:

9. **Not run here (no build):** overflow of the fourteen check slides with
   one more line; Lecture 1 slide 44 with a fifth row and a fourth column;
   Lecture 14 slide 55. Run `pnpm qa --only <slug>` for each deck and
   `mkdocs build --strict` for the page.
10. **Order of work:** the component and the gallery; `terms.json` and
    Lecture 1; the other thirteen tags (one commit per deck is enough: a
    prop and a note line); the lecture pages' lines; `checks.md` and the
    nav line; the seminar pages last, after the session that edits them
    now has finished.
11. Seminar 7's validate bullets are to be sorted when its page is edited;
    Seminars 5 and 11 have none today and read "not checked here" unless
    one is written.

---

## 11. Corrections after the build and its check (22 December 2026)

The text above is kept as it was written. Where it differs from this list,
the list holds.

- **Lecture 10.** "The mass by a second fit, to 0.01" is validation by rule
  2.3: the hand took another range and other shapes. The verification is run
  3's own range and shapes fitted on bins of 1 MeV/c², 21 282 candidates
  against 21 281.
- **"5 of 16 runs" (sections 4, 5 and 7).** The sixteen are the runs of the
  four lectures where something was found, a denominator chosen by the
  outcome. Written instead: "in five runs", with the lectures and their
  counts where the place allows, and no share. Section 5's table row reads
  "one found wrong in 5 runs; the number stood"; its note "in five runs";
  the paragraph for Lecture 14's page "In five runs a check found …".
- **Section 6.** The paragraph "Each result goes into `AI_USE.md` …" is
  indented by four spaces: Python-Markdown ends the list at three. The
  set-up step of each page names the four labels as they are typed.
- **Section 6.2.** The model entry's last line closes the check with its
  number: "the 5 days not measured can move the mean to 23.5 or 25.3 °C".
- **Section 2.2.** The one line of "validation" no longer says "the
  reference and the model": in Lecture 1 the only model is the language
  model. It reads "the rows, the definition and what the result is compared
  with suit this use".
- **Section 2.1.** Roache 1998 was read again in the paper: "Following Boehm
  and Blottner, we adopt the succinct description of verification as
  'solving the equations right' and of validation as 'solving the right
  equations.'" The pages name all three.
- **Lecture 13.** Reading the file is 93 to 96% of the run, not 93 to 95%:
  run 3 gives about 95 of 99 ms.
