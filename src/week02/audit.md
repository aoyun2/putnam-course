# Week 2 audit: Strong Induction and Recursion

Written 28 December 2026 (scheduled Monday 9:50 am run). Later that day Aaron pushed the course back one week: the Week 2 materials stay posted, the set is due Sun 10 Jan 2027 and Quiz 2 is on Mon 11 Jan.

## Week, sources, objectives

- Dates: Monday 28 December 2026 to Sunday 3 January 2027 (syllabus week 2, Unit 1). Problem set due Sun 3 Jan 11:59 pm; Quiz 2 on Mon 4 Jan.
- Sources read for this run: P&B §1.2 from "strong induction" to the end of the section (book pp. 7–10; strong form, the 24th Putnam example, multiplicative functions and Erdős's theorem, exercises 23–30, the Cauchy-induction example of Bușneag–Maftei, exercises 31–32); Engel ch. 8 (the fifteen Fibonacci identities, problems 8.10, 8.11, 8.14, 8.15, 8.19, 8.22, 8.24, 8.27, 8.29, 8.34, 8.39 and their solutions); Engel §14.3 (working backwards, problems 14.17–14.21 and solutions); ACPS 2.2.1, 2.2.11, 2.2.13, 2.2.23, 2.2.24, the strong-induction part of §2.3 (2.3.8, 2.3.9) and its exercises 2.3.11–2.3.35, and all of §2.4 (examples 2.4.1–2.4.6, exercises 2.4.7–2.4.29). Books are on the private artifact; nothing from them is on `main` beyond problem statements.
- Objectives: use strong induction with the right number of base cases; break a polygon, tree or set into smaller pieces of unknown size; prove AM–GM and similar inequalities by forward–backward induction; derive Fibonacci identities from the addition formula, Cassini and the matrix; prove Binet's formula, the gcd theorem, Zeckendorf's theorem; solve Josephus by halving; prove Prouhet's power sums; recast a problem as a picture, a coloring or a statement in another frame; work backwards.
- Prerequisites (Section 1, T1–T9): induction principle, well-ordering, combinations of common divisors, Euclid's lemma in general form, binomial coefficients with Pascal's rule and the binomial theorem, strengthening, a hypothesis for all values of a second variable, the convex angle sum, the intermediate value theorem. Each links to Week 1.
- Topic notes: the Week 2 entry in `standards/topic-notes.md` was rewritten before writing.

## Checklist coverage (standards/topic-checklist.md, Week 2)

| Item | Anchor |
|---|---|
| Strong induction; several base cases | `thm-strong`, `ex-russia`, the 3x + 5y example and caution |
| Forward–backward induction; AM–GM | `thm-amgm`, `ex-busneag`, `fig-amgm` |
| Induction on two variables; structures (trees, sets) | `thm-fibgcd` (induction on m + n), `fact-tree`, subsets paragraph in §2.5, `ex-diagonal` |
| Recursive definitions | §4.1, `fact-binet`, `ex-josephus`, `fact-prouhet` |
| Putnam 1963 example; multiplicative functions; Erdős's theorem (statement) | `ex-putnam63`, `thm-erdos` |
| Fibonacci: Binet, matrix, Cassini, divisibility, gcd, Zeckendorf | `fact-binet`, `fact-cassini`, `fact-fibdiv`, `thm-fibgcd`, `ex-zeckendorf` |
| Engel's identities 1–15 | 1 `fact-binet`; 2 `fact-fibbinom`; 3 `fact-fibsquares`; 4, 5 `fact-cassini`; 6 §4.1 list; 7, 8 X2; 9 `fact-fibdouble`; 10 X3; 11 X1; 12 `fact-fibdiv`; 13 `thm-fibgcd`; 14 convergents in §4.2; 15 X4 (corrected) |
| Josephus; Thue–Morse | `ex-josephus`, §4.7 and `fact-prouhet` |
| ACPS 2.4 strategies; working backwards (Engel 14.3) | §5: `ex-monk`, `ex-lattice`, `ex-chessboard`, `ex-trig`, `ex-planets`, `ex-hat`, `ex-1993`, `ex-circle` |
| Added in this sweep (see checklist): interior diagonal and triangulation, general angle sum, 3-coloring, gallery theorem, tree edges, Bușneag example, tilings and the addition formula, convergents, Prouhet | anchors above, `ex-threecolor`, `ex-gallery` |

## Worked examples of the cited sections

| Source | Where |
|---|---|
| P&B §1.2 Putnam 1963 example | `ex-putnam63` |
| P&B §1.2 Bușneag–Maftei example | `ex-busneag` |
| ACPS 2.2.1 / 2.3.8 (Russia 1995) | `ex-russia` |
| ACPS 2.3.9 | `ex-threecolor` |
| ACPS 2.3.10 | Week 1 `ex-wallis` |
| ACPS 2.1.2 (monk, used in the text of 2.4) | `ex-monk` |
| ACPS 2.4.1, 2.4.2, 2.4.3, 2.4.4, 2.4.5, 2.4.6 | `ex-lattice`, `ex-chessboard`, `ex-gallery`, `ex-trig`, `ex-planets`, `ex-hat` |
| ACPS 2.2.24 (Josephus; checklist item) | `ex-josephus` |

## Exercises of the cited sections

| Exercise | Where |
|---|---|
| P&B 23 | handout `ex-zeckendorf` (with Engel 8.29) |
| P&B 24 | handout `fact-fibdouble` |
| P&B 25 | X1 |
| P&B 26, 28, 30, 31 | graded Problems 1–4 |
| P&B 27 | X6 |
| P&B 29 | handout `ex-diagonal` (with Engel 8.10(a),(b)) |
| P&B 32 | X7 |
| Engel 8.10 (a)(b) / (c) / (d) | `ex-diagonal` / `ex-threecolor` / X8 |
| Engel 8.11, 8.22, 8.34, 8.39 | graded Problems 5–8 |
| Engel 8.24 | graded Challenge 9 |
| Engel 8.14, 8.15, 8.19, 8.27 | X9, X10, X11, X12 |
| Engel 8.29 | `ex-zeckendorf` |
| Engel 14.17, 14.20 | `ex-circle`, `ex-1993` |
| Engel 14.18, 14.19, 14.21 | X35, X36, X37 |
| ACPS 2.3.11–2.3.18 | X13 (2.3.11), X14 (2.3.12), X15 (2.3.13, 2.3.14), X16 (2.3.15), X17 (2.3.16), X18 (2.3.17, 2.3.18) |
| ACPS 2.3.19, 2.3.20 | deferred to Week 7 (checklist) |
| ACPS 2.3.21 | Week 1 `thm-euclid` |
| ACPS 2.3.22, 2.3.23, 2.3.24–2.3.25, 2.3.26, 2.3.27 + 2.3.29 | X19, X20, X21, X22, X23 |
| ACPS 2.3.28 | X10 (same as Engel 8.15) |
| ACPS 2.3.30 | X24 |
| ACPS 2.3.31 | deferred to Week 5 (monovariant) |
| ACPS 2.3.32 (a)–(g) | X2 (a, b), X5 (c), `fact-binet` (d), `fact-cassini` (e, f), `fact-fibdouble` (g) |
| ACPS 2.3.33 | deferred to Week 27 (Pick's theorem) |
| ACPS 2.3.34 | Week 1 extra practice, added with Engel 8.20 after the Week 1 set is graded (it would hint graded Week 1 Problem 11, still open in the late window) |
| ACPS 2.3.35 | graded Challenge 10 |
| ACPS 2.4.7, 2.4.8 | X25 |
| ACPS 2.4.9, 2.4.10, 2.4.12, 2.4.13 | X26, X27, X28, X29 |
| ACPS 2.4.11 | Week 1 `fig-gnomon` |
| ACPS 2.4.14, 2.4.15 | X30 |
| ACPS 2.4.16 | deferred to Week 10 (counting faces) |
| ACPS 2.4.17 | handout `ex-planets` (completes 2.4.5) |
| ACPS 2.4.18, 2.4.19, 2.4.20, 2.4.23 | X31, X32, X33, X34 |
| ACPS 2.4.21, 2.4.27 | deferred to Week 8 |
| ACPS 2.4.22, 2.4.24 | deferred to Week 16 |
| ACPS 2.4.25 | deferred to Week 12 |
| ACPS 2.4.26, 2.4.28 | deferred to Week 27 |
| ACPS 2.4.29 | deferred to Week 5 |

Graded problems: solutions are not published (handout standard 5b). Extra practice X1–X37: hints in the notes for the harder ones, full solutions in `solutions.tex`.

## Statement checks

Problem statements were compared with the text layer of the books, and the Engel identity page with the rendered page image (book p. 206): P&B 23–32 match (P&B 31 typeset as in the book; P&B 32 "nonnegative"); Engel 8.11, 8.14, 8.15, 8.19, 8.22, 8.24, 8.27, 8.34, 8.39, 14.17–14.21 match; ACPS exercises match, with self-contained wording where ACPS refers to another exercise (2.3.23 via 2.2.13, 2.3.30 via 2.2.11). Engel 15(a) prints Σ_{i≥1} 1/F_n = 4 − t; this is false (the sum is 3.3599…); the intended sum is over F_{2^k} (Millin series), as X4 states. Engel 8.27's bound (3n + 4)/2 is weaker than the true maximum (3n − 4)/2; X12's solution proves the sharper bound.

## Computations (scratchpad `checks/w2a.py`, `checks/w2b.py`, `checks/poly.py`)

- Russia 1995 recursion; a_n = n² satisfies the equation for all m ≥ n < 30.
- Fibonacci identities 1–14 and the addition formula for 1 ≤ m, n < 40; gcd(F_m, F_n) = F_gcd; the three limits of identity 15 (2.381966 = 4 − α, 0.618034, 1.618034); convergents F_{n+1}/F_n for n < 10.
- Engel 8.11 brute force n ≤ 11 against F_{⌊n/2⌋+2}F_{⌈n/2⌉+2}; 8.22 brute force N ≤ 9; 8.34 closed form a_n = 1/3 + 2^{−n} + 2/(3·4^n) for n ≤ 11 (exact rationals); 8.39 coprimality for p ∈ {1, 3, 5, 7, −3}.
- Josephus: simulation equals 2ℓ + 1 for n < 300. Thue–Morse: A_3 = {0,3,5,6}, B_3 = {1,2,4,7}, power sums 4, 14, 70 equal and cubes 368 ≠ 416; k = 4 sums equal up to cubes.
- ACPS 2.4.1: 31 lattice points (rows 6, 6, 7, 6, 6); Pick check I = 32 − 2 + 1. ACPS 2.4.4: x = 24/25 gives 8 = 8; second root sin(2φ/3) ≈ 0.416 also checked.
- Engel 14.17: no start with four ones reaches nine ones (exhaustive). Engel 14.19: possible exactly for n = 1, 2, 4, 8 among n ≤ 12 (search). Engel 14.20: backward continuation 5,1,7,3,6,7,3,9,5,4,1,9,9,3; forward, 7367 first appears at index 1552, period 1560. Engel 14.21: 2^{n−1} for n ≤ 7.
- X29 (bug): grid search over paths through two axis points gives 30.3011 = √170 + √298. X30–X34 answers computed (12/11 h, 80 steps, 8, √5, 2/√7, √10289).
- Figures: hexagon (0,1.3), (2.4,0), (3.9,0.4), (1.4,1.4), (3.9,2.4), (2.2,2.8) is simple and counterclockwise, D inside ABC, AC crosses two sides, BD, CD, DA interior; 3-coloring checked edge by edge; monk crossing (10.1977, 0.6981) by root finding; Fibonacci squares 1, 1, 2, 3, 5, 8 tile 8 × 13; Josephus survivors for n = 10; f(n) = n squeeze plot.

## Build and checks

- `TEXINPUTS=<stub>: python -B scripts/ink_figures.py src/week02/notes.tex src/week02/solutions.tex src/week02/pset.tex` (12 inked figures in the notes, 25 pages; solutions 8 pages; problem set 2 pages). The stub is an empty `inconsolata.sty` outside the repository (the cloud workspace lacks inconsolata; Week 2 has no typewriter text). PDFs moved to `week02/`.
- `python -B scripts/check_handout.py src/week02 week02`: first run 9 findings (an inline `\dfrac`, a clipped question "Which one?", three tall inline formulas, three dense paragraphs); all fixed, final 0 findings.
- `python -B scripts/check_figures.py src/week02/notes.pdf`: first run 3 findings (labels z, f(1) = 1 and (x − y)² touching strokes); fixed, final 0. `check_ink.py src/week02`: 0.
- Figure sheets (`check_figures.py --sheet` in the scratchpad) viewed after the final build. For each figure: arrows and shading mark the intended objects (the triangle T, the parts L and R, the moved diagonal, the cut in the strip, the lattice points inside the parallelogram); numbers agree with the text. Fixed after viewing: the domino-across row of the strip figure (first version had no domino across the cut), the coloring figure (first version shaded a part R that is not a part of the triangulation for that T), the guide line running into the f(12) label, and the monk axis label collision.
- Every page of notes, solutions and problem set viewed at about 55 DPI contact sheets after the final build; the figure sheets were viewed at full size. Pages 7, 9 and 12 of the notes end about a quarter blank because a section heading moved to the next page; left as is.
- `python -B scripts/verify_all.py`: 7 packets checked, 0 findings.

## Cold read

One independent reader (a fresh agent given only the two sources and `writing-core.md`) checked the mathematics and the writing. It found no wrong answer and no index error, and reported: a reversed condition in X29's last sentence; the circle example's claim "whatever the start" (false for nine zeros); "p places later" in the digits example (should be a multiple of p); the planets solution's undefined P and the tie case; a wrong week for Pick's theorem; ties in the diagonal proof; symbol clashes (t_n for tilings, convergents and Thue–Morse; α for an exponent and the golden ratio); the binomial theorem missing from the prerequisites; the unproved lower bound in the gallery problem; and seven sentences against the writing core. All were fixed (tilings now w_n, convergents c_n, the exponent c). Rubric: Story PASS, Picture/idea/proof PASS, Language PASS after the fixes, Complete PASS with the deferrals listed above, Layout PASS, Automated gate PASS. Aaron has not read the handout.

## Answer leakage (handout standard 5b)

- No graded Week 2 problem is used as an example, and none has a printed hint or solution. The shortcuts name methods (forward–backward induction, recursions, telescoping) that graded problems use, as intended; the item that pointed at the midpoint condition of Problem 4 was made general.
- Week 1 set (still in its 48-hour late window): ACPS 2.3.34 and Engel 8.20 (tromino with any square removed) are not published, since they would hint Week 1 Problem 11.
- Quiz 2 (Mon 4 Jan) was compared with the handout, the graded set and the extra practice; none of its problems appears there. The quiz is on the private artifact only, and nothing about it is in this audit.

## Not done

- `aoyun2/berkeley` could not be compared: this session's GitHub access is limited to `aoyun2/putnam-course`. The templates and checkers here were synced on 23 Dec 2026. Acceptance: a run with access compares `templates/handout.sty`, `templates/figure-ink.sty`, `scripts/check_handout.py`, `scripts/check_figures.py` and the standards, and carries over changes.
- The Week 1 open items (ACPS 2.1 examples other than 2.1.2, ACPS 2.2.4–2.2.8 and the 2.2 exercises) are still open; this run placed ACPS 2.1.2 and the 2.3 exercises.
