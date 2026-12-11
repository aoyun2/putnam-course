# Week 1 audit: Contradiction and Induction

Rebuilt on 24 November 2026 in the Berkeley handout format (templates/handout.tex, evan `[mdthm,colorsec,noasy]`, `figure-ink.sty`).

## Week, sources, objectives

- Dates: Monday 23 November to Sunday 29 November 2026 (syllabus week 1, Unit 1: strategy).
- Sources: P&B §1.1 (argument by contradiction), §1.2 up to strong induction; ACPS §1.2, §2.1–2.3; Engel Ch. 8, problems 1, 2, 5, 8 in the text, 12, 13, 25 in the sets.
- Objectives: orient on a problem (hypothesis, conclusion, four starting strategies); negate statements correctly; prove by contradiction, including the "infinitely many" pattern and parity arguments; write induction proofs; find the inductive step in five ways (find P(k) in P(k+1), choose the variable, remove a piece, strengthen, generalize); recognize the standard induction errors.
- Prerequisites: none from earlier weeks. Background facts T1–T5 (division with remainder, well-ordering, binomial theorem, prime factor exists, difference of powers) come from earlier courses and are stated with one-line reasons.
- Graded set: 12 required + 3 challenge, unchanged from the posted pset (Classroom assignment 898009711742, due 29 Nov 23:59).

## Content kept from the previous version

Every result, example, trap and figure of the 23 November handout is kept: squeeze fact and Hungary 1926; negation table and its traps; Euclid; the 30031 trap; mod 4 definition and closure fact; primes ≡ 3 mod 4 (923 = 13·71) and the 21 = 3·7 trap; difference divisibility; finite roots; Euler's polynomial problem; x⁵+x+1 parity example and the "parity is not always enough" trap; Tomescu; contradiction vs contrapositive; induction principle with proof; how to write an induction proof; Euclid's lemma; binomial lemma; Fermat; two-coloring the regions of lines; Engel 8.8 remark; Mantel (Engel 8.1) with its traps; the Q_n strengthening; Engel 8.5 nested radical; horses; base case n² + n; step range; P(k+1) circularity; two variables; tools list.

Added: "Facts used from earlier courses" (T1–T5), "The question" boxes, idea boxes, numbered proof steps, a shortcuts box for each induction part, the nested-radical plot, the extra practice X1–X6 with keyed hints, and the solutions file.

## Statement checks

Compared against the PDFs (P&B: PDF page = book page + 14; Engel by chapter offset).

| Item | Source | Result |
|---|---|---|
| Problems 1–12, Challenges 13–15 | P&B 1, 14, 2, 3, 6, 7, 10, 16, 18, 17, 9, 19; Engel 8.25, 8.2, 8.12 | Same text as the posted pset (checked 18 Nov). The P&B text layer shows "f(x) = f(y)" in Problem 6 because the ≠ glyph is lost in extraction; the printed page has ≠. |
| X1 | P&B 4 | Matches. |
| X2 | P&B 8 | Matches. |
| X3 | Engel 8.13 | Matches except the range: the book prints "n > 0", which leaves a₁ undefined; the handout uses n ≥ 0. Engel's solution computes from a₀, so n ≥ 0 is the intended range. |
| X4 | P&B 12 | Matches. |
| X5 | P&B 15 | Matches. |
| X6 | P&B 20 | Matches. |

## Computations

Commands run in the scratchpad (`checks/x.py`, sympy 1.x, Python 3):

- 30031 = 59 · 509; 923 = 13 · 71; 21 = 3 · 7.
- x² + x + 41 at x = 40: 41²; at x = 41: 41 · 43; prime for x = 0..39.
- Four consecutive products 24, 120, 360, 840 = 5² − 1, 11² − 1, 19² − 1, 29² − 1.
- Pascal rows 2–7: interior entries divisible by n exactly in rows 2, 3, 5, 7; non-divisible entries 6 (row 4), 15, 20, 15 (row 6). The figure colors are computed in TikZ from the same rule.
- Mantel: largest triangle-free graphs on 4 and 6 vertices have 4 and 9 edges (exhaustive search, 18 Nov).
- Q_n step condition: (2n+1)²(3n+3+c) ≤ (2n+2)²(3n+c) ⇔ 0 ≤ (4c−3)n + 3(c−1) (sympy expansion); c = 1 gives (2k+1)²(3k+4) = 12k³+28k²+19k+4 and (2k+2)²(3k+1) = 12k³+28k²+20k+4.
- Nested radical R₂ for N = 2..15: 1.4142, 1.8612, 2.2134, 2.4476, 2.5885, 2.6685, 2.7122, 2.7355, 2.7479, 2.7543, 2.7577, 2.7594, 2.7603, 2.7607; R₂(200) ≈ 2.761207. The plot uses these values.
- Line-coloring figure: lines y = x/2 + 1/2, y = −3x/2 + 9/2, ℓ: y = x/10 + 4/5. In the box [0,4]×[0,3], ℓ meets the first line at x = 3/4 and the second at x = 37/16, so it crosses three regions (caption). Shaded cells are explicit half-plane intersections (odd count of chosen sides).
- X1 figure: a = 1.6, b = 1.4 = 7a/8, θ = 51.89°, circle height 0.9875, radius 1.2589 ≈ 0.79a, chord 1.4; identity a sin θ = b√(1 − b²/4a²) checked symbolically.
- X3: 3a⁴ + 4a³ + 1 = (a+1)²(3a² − 2a + 1) (sympy); a₁..a₅ end in exactly 2, 4, 8, 16, 32 nines.
- X5: (n/3)ⁿ < n! for n = 1..11; n! < (n/2)ⁿ fails for n = 1..5 and holds for n = 6..11; 6! = 720 < 729; 2 ≤ (1 + 1/n)ⁿ < 3 for n = 1..199.
- X4: inequality checked at 8700 random (n, x) pairs.
- X6: all 339 824 instances with 2 ≤ n, m ≤ 4 and sum < mn have a balancing choice; (3,3) vs (2,2,2) with sum mn = 6 has none.

## Figures (inspected at 240 DPI, 24 Nov)

Handout: pairing and number line; Euler plot; Tomescu table; induction chain; Pascal triangle; line coloring (3 panels); Mantel (2 panels); Q_n step-condition plot; nested radical plot; horses. Solutions: X1 sphere. Problem set: L-tromino.

Fixes made during inspection: the pairing label moved off the blue arc; line-coloring cells rebuilt as half-plane intersections (the even-odd fill shaded the top region in panel (a)); `rounded corners` removed from ink rectangles (the ink decoration fails on them); plot lines and plot marks split into separate `\addplot` commands (the ink decoration fails on marks); X1 labels O and b moved off strokes. The thin horizontal edges of the Mantel graph look broken at 240 DPI; at 600 DPI they are solid, so this is resampling only.

## Answer leakage (handout standard 5b)

- No graded problem appears as an example, and no graded problem has a printed hint or solution.
- Methods that graded problems use are taught, as intended: the strengthening of Way 4 (useful for Problem 10) and the two-coloring of line regions (a step toward Challenge 15). The two-coloring example was in the handout before the set was posted.
- Quiz 1 (Monday 30 November) was compared with every handout example and none of its problems appears; the quiz stays on the private artifact until it is given.
- Solutions on `main`: extra practice X1–X6 only.

## Unchecked

- The ACPS section numbers (§1.2, §2.1–2.3, 1.2.1, 2.3.7) are from the 3rd edition table of contents as cited in the earlier handout; the ACPS PDF was not reopened for this rebuild.
- Rendering on mobile PDF viewers.

## V3 Ink Figure Audit (2026-11-30)

- Replaced raw `\fill circle` dots (`notes.tex` Figs. 1, 7, 10; `solutions.tex` Fig. 1) with `plot[only marks, mark=inkdot]` markers (`O` red, `P` green, graph/sequence points in role ink colors).
- Replaced vector curly braces (`notes.tex` Fig. 1) with `ink guide` vertical drops and `\InkStroke` dimension bars; adjusted tick spacing so $m(m+2)$ and $(m+1)^2$ have clear whitespace.
- Updated Fig. 3 (Tomescu matrix), Fig. 4 (induction chain), Fig. 5 (Pascal's triangle with framed tiles and `\InkLabel` digits), Fig. 6 (anchored $\ell$ inside panel (b)), Fig. 7 (stippled $G'$ block with internal edges and staggered vertices), Fig. 8 (consistent hollow `inkring` markers for both failing cases), and `solutions.tex` Fig. 1 (3D sphere equator and dotted `ink guide` back half for circle $C$).
- Verified two-pass `pdflatex` clean compilation, zero trailing-colon cutoffs, and 240 DPI visual inspection across `notes.pdf`, `pset.pdf`, and `solutions.pdf`.

## Ink figure pass (2026-12-02)

- `templates/figure-ink.sty` replaced from `aoyun2/berkeley`: each Stealth arrowhead is now drawn on its own (uneven flanks, wings a little off true, thin round-joined outline, bleed beads, paper-fibre bites), and `inkdot` / `inkring` draw an uneven, out-of-round outline instead of a perfect circle.
- `notes.tex` Fig. 2 (squeeze): the labels $2m$ and $1$ sat on white boxes cut into the dimension lines. They now sit above the lines on the `\InkLabel` glyph halo; no filled label boxes remain.
- New `scripts/check_ink.py` (same rules as the Berkeley checker): `python3 scripts/check_ink.py src samples` reports 0 findings.
- Rebuilt `notes.pdf` (17 pages), `solutions.pdf` (3), `pset.pdf` (2) and `samples/ink-figures/samples.pdf` twice each with `TEXINPUTS=.:../../templates//:`; page counts unchanged, 0 overfull boxes. Inspected the squeeze figure at 200 DPI.

## Coverage of the sources (2 Dec 2026)

Required by the topic checklist (`standards/topic-checklist.md`, Week 1) and workflow step 1 in `CLAUDE.md`.

**Checklist items → handout anchors.** Problem-solving process: §2.1 (Orientation, four strategies, strategy/tactic/tool, crux move; `fact-squeeze`, `ex-hungary`). Negation and contradiction: §2.2 negation table and traps; contrapositive subsection. Euclid and primes ≡ 3 mod 4: `thm-euclid`, `def-mod4`, `fact-onemod4`, `ex-threemod4`. Integer polynomials: `fact-poly`, `fact-roots`, `ex-euler`. Rational roots and parity: `ex-parity`. Induction principle and writing: `thm-induction`. Five ways: Way 1 (`lem-euclid`, `lem-binom`, `thm-fermat`), Way 2 (`ex-lines`), Way 3 (`ex-mantel`), Way 4 (`ex-wallis`, `ex-towers`), Way 5 (`ex-radical`). Induction errors: `ex-horses` and the edge-case traps. Towers against iterated factorials: `ex-towers`.

**P&B 1.1 (worked examples):** Euclid's theorem → `thm-euclid`; Euler's prime-valued polynomial → `ex-euler`; Tomescu → `ex-tomescu`.
**P&B 1.1 (exercises 1–10):** 1 → Problem 1; 2 → Problem 4; 3 → Problem 5; 4 → X1; 5 → X7; 6 → Problem 6; 7 → Problem 7; 8 → X2; 9 → Challenge 13; 10 → Problem 8.
**P&B 1.2 up to strong induction (worked examples):** coloring regions of lines → `ex-lines`; Fermat's little theorem → `thm-fermat`; 5th Putnam towers → `ex-towers`. (The 24th Putnam strong-induction example is in Week 2.)
**P&B 1.2 (exercises 11–22):** 11 → X8; 12 → X4; 13 → X9; 14 → Problem 2; 15 → X5; 16 → Problem 10; 17 → Problem 12; 18 → Problem 11; 19 → Challenge 14; 20 → X6; 21 → X10; 22 → X11. Exercises 23–24 follow strong induction and are deferred to Week 2.
**Engel 8 (39 problems):** 1 → `ex-mantel`; 2 → Problem 9; 3 → X12; 4 → X13; 5 → `ex-radical`; 6 → Week 22 (Vieta jumping); 7 → X14; 8 → remark after `ex-lines`; 9 → X15; 10, 11 → Week 2; 12 → Challenge 15; 13 → X3; 14, 15 → Week 2; 16 → X16; 17 → X8 (same identity as P&B 11); 18 → X17; 19 → Week 2; 20 → after grading (generalizes Problem 11); 21 → X18; 22 → Week 2; 23 → X19; 24 → Week 2; 25 → Problem 3; 26 → X20; 27 → Week 2; 28 → X21; 29 → Week 2; 30 → X22; 31 → Week 10; 32 → X23; 33 → X24; 34 → Week 2; 35 → Week 27; 36 → X6 (same as P&B 20); 37 → X25; 38 → X26; 39 → Week 2.
**Engel 8 introduction (Fibonacci identities 1–15):** Week 2.

**Statement checks for X7–X26.** P&B 5, 11, 13, 21, 22 and Engel 8.3, 8.4, 8.7, 8.9, 8.16, 8.18, 8.21, 8.23, 8.26, 8.28, 8.30, 8.32, 8.33, 8.38 match the book text. Engel 8.37 prints the third number as 10117, which is not divisible by 53 (10117 = 53 · 190 + 47); Engel's own solution (consecutive differences 9010 · 10^k) fixes the sequence as 1007, 10017, 100117, …, which the handout states, with the pattern written out. X25 and X26 add a parenthetical describing the digit pattern. X20 adds the assumption that the entries are distinct (needed for "the largest numbers" to be defined; Engel's solution uses it implicitly). Engel's printed solutions to 8.23 (assumes a triangle exists) and 8.26 were not followed; the course solutions handle the triangle-free case and the choice of the largest singly marked entry explicitly.

**Computations (`checks/w1x.py`, all passed).** Towers: f_m < g_m < f_{m+1} for n = 3..6, m = 1, 2 (exact); n! < n^{n−1}, n·n! < n^n, (2n)! > n^n (n = 3..39); t! > n^t for 2n² < t < 3n²; the lemma G_m < n^{G_{m−1}} for m = 1, 2, n = 3, 4. k − C(k,2) ≤ 1. P&B 11 identity n ≤ 30 (exact). P&B 13 on 20 000 random inputs. P&B 21 construction: g odd and h(2 − x) = −h(x) on a grid of 81 points with random f. P&B 22: 2 · 25^{n−2} is a sum of k nonzero squares for k = 2..n, n ≤ 5. Engel 8.3: every tournament on ≤ 6 vertices has such a city (exhaustive). Engel 8.4 for n ≤ 29 (exact). Engel 8.7 (60 terms). Engel 8.16 for n < 60 (exact). Engel 8.18 for n < 40. Engel 8.21 on 20 000 random configurations. Engel 8.23: maximum edges of K4-free graphs on n ≤ 6 vertices (exhaustive) ≤ n²/3; step algebra exact. Engel 8.26 on 3000 random matrices. Engel 8.28 for k ≤ 3 (random). Engel 8.30: reachable sets for n ≤ 25 by breadth-first search equal the octagon description for n ≥ 3, counts 1, 8, 33, 76 and 7n² + 4n + 1; O_2 \ R_2 = {(±2, ±2)}. Engel 8.32: the doubling construction gives Latin rows and columns up to 32 × 32. Engel 8.33 for n < 40 (exact). Engel 8.37 (corrected) and 8.38 for 40 and 60 terms; 9010 = 53 · 170, 108300 = 19 · 5700.

**Figures.** New: knight squares after 3 moves (solutions, X22), coordinates from the breadth-first search; inspected at 240 DPI. `scripts/check_ink.py`: 0 findings on notes and solutions.

**Build note.** `templates/handout.sty` loads `inconsolata`, which is not installed in the build workspace and cannot be installed there (TeX Live too old for `tlmgr`). Week 1 sets no typewriter text, so the PDFs were built with an empty local stub of the package (outside the repository); `pdffonts` confirms no typewriter font in any of the three PDFs, so the output is the same as with the real package.


## Standards, Typography & Zoomed-Out Figure Sync (2026-12-06)

- Synced `templates/figure-ink.sty`, `templates/handout.sty` (single-line centered / multi-line justified `\figcap`, `\widowpenalty`/`\clubpenalty=10000`, `\qboxnum`/`\revisit`, `\hb@listbreak`), and `standards/handout-standard.md` (Section 0 pedagogical craft & anti-rigidity) from `aoyun2/berkeley`.
- Fixed all 51 `check_handout.py` findings across `src/week01/notes.tex`, `src/week01/solutions.tex`, and `week01/{notes,solutions}.pdf` (exact box-clipped line endpoints on p11 line-coloring figure clearing 12 `label-on-line` hits; `\Needspace{10\baselineskip}` on `Edge cases and traps` clearing p15 `heading-at-bottom`; nudged `$a$` off the sphere radius in `solutions.pdf` p1; moved all long inline computations and matrix expressions into display math; replaced vague trig formula names with explicit identities).
- Rebuilt `week01/{notes,pset,solutions}.pdf` via two-pass `pdflatex` (`overfull=0` on all three); `check_handout.py` and `scripts/check_ink.py` both report `0 findings`, verified visually at 96 DPI.

## Prose pass (2026-12-09)

- Removed second-person address (`you`, `your`) from the notes in favour of `we`; removed "Notice that" and "rather than"; the hint-policy sentence no longer gives study advice and states the rule only.
- Build: `python -B scripts/ink_figures.py src/week01/notes.tex` (10 inked figures synced), PDF moved to `week01/notes.pdf`; `python -B scripts/check_handout.py src/week01/notes.tex`: 0 findings.

## Section heading (2026-12-09)

- The first section is titled "Contradiction and induction" instead of "This week". Rebuilt with `python -B scripts/ink_figures.py src/week01/notes.tex`, PDF moved to `week01/notes.pdf`; `check_handout.py`: 0 findings.

## Reader address and line breaks (2026-12-10)

- The four moves in the notes are small cases, penultimate step, wishful thinking, and fewer variables. The notes do not address the reader. The syllabus names the same four moves. `templates/handout.sty` now keeps inline math on one line (`\binoppenalty` and `\relpenalty` are 10000), matching the current Berkeley handout rule. The syllabus and the submission template still address the student.
- `python -B scripts/check_handout.py src/week01/notes.tex src/week01/solutions.tex src/week01/pset.tex`: 0 findings.
- Rebuilt `notes.pdf`, `solutions.pdf`, and `pset.pdf` with `python -B scripts/ink_figures.py` and copied them to `week01/`. Rebuilt `syllabus.pdf` with two `pdflatex` passes. `python -B scripts/verify_all.py`: 4 packets, 0 findings.

## Content-only pass (2026-12-09)

- Notes: the graded-set and extra-practice lead-ins no longer repeat the due date, Classroom, point values or the hint policy (the syllabus and the problem set state them); solutions: removed the sentence about when graded solutions appear.
- Rebuilt notes, problem set and solutions with `python -B scripts/ink_figures.py` and moved the PDFs to `week01/`; `python -B scripts/verify_all.py`: 4 packets, 0 findings; the margin, footer and frame-overflow scans of `week01/*.pdf` and `syllabus.pdf` report nothing.
