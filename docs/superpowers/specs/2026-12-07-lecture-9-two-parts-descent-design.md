# Lecture 9 in two parts: hardware, then fitting by walking downhill and automation

Date: 7 December 2026, the evening before the lecture (8 Dec, 15:00).

## What the lecturer asked (7 Dec 2026)

- "I didn't understand the first 15 slides at all"; "'A model has parameters' is not a statement for a lecture"; "no question first, I don't like that style".
- "There is too little about hardware, I want to introduce a bit the main components, show something about GPU, show something about future hardware, some videos on transistors or smth... then very gradual introduction to fitting".
- "These surfaces with a path downhill are very good, I want them as the main star of the fitting lecture but with self contained introduction to the maths behind it".
- "I usually don't have time to go through python snippets, let's focus on interactive demos with sliders, 3d rotations. Also some quick check questions during the lecture ... the answer shows on click (not multiple choice)".
- "Carefully review and rework this lecture. Can even split hardware and fitting / automation into two parts (as they are different). I will have them separate next year, this year I just ran out of time."
- "then prepare a very nice illustrative example for the seminar (using snakemake)".

## Decisions

1. **One deck, two parts, this year.** Part 1 · Hardware; Part 2 · Fitting and automation. Each part opens with its own section slide. Two decks next year: a deck of ~35 min fails the 105–145 min gate, and `pnpm week`, the glossary file `glossary/09.md` and `lecture_9.md` assume one deck per week.
2. **Titles name what a slide shows or does**: no principle stated as a title, no question as a title or opener.
3. **No Python on the main path**; demos with sliders and 3D instead; Quick Check slides (question, answer on a click) after each step of the argument.
4. **Part 1** grows to ~35 min: the main parts of a computer, the memory hierarchy, the transistor (with videos), fifty years of transistor counts, the CPU and the GPU, work that splits, sums in pairs, the FPGA, the LHC trigger chain, which chip for which work, what comes next (future hardware).
5. **Part 2, fitting**: the maths built up from four numbers: misses, squares, S(μ), the derivative, then **gradient descent** (the update rule, three steps by hand, the step size live, 1 − 8η, where the steps stop: the mean); then a line: S(a, b) as a surface, the update rule for two parameters, the path on the map and **the path on the turning surface with a live step size** (the main demo); then the uncertainty (error bars, σ, the Gaussian, the pull, χ², Δχ² = 1), what the line misses, the trend of ten years.
6. The closed form (normal equations, the five sums) moves to For the Curious: the descent reaches the same line, and the room sees how.
7. **Automation**: the chain of files, rebuild.sh, delete and compare, the environment, Git, the README, a step out of date (demo), the same steps as rules.
8. **Seminar 9**: a Snakemake example that shows the parallel jobs of the hardware part and draws its own DAG (separate brief).
