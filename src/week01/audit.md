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

## Definitions pass (2026-12-09)

- Notes: the statement of the principle of induction now names the base case, the inductive step and the induction hypothesis where they are introduced, so the later uses ("by the induction hypothesis", "the induction hypothesis may be too weak") refer to a defined term.
- Rebuilt the notes with `python -B scripts/ink_figures.py src/week01/notes.tex` and moved the PDF to `week01/notes.pdf`; `check_handout.py`: 0 findings; `verify_all.py`: 4 packets, 0 findings.

## Refinement pass (2026-12-11)

**Sources re-read.** P&B §1.1–1.2 (PDF pp. 15–26) and ACPS §2.2–2.3 (text layer of `ACPS.pdf`), to check the worked examples against the handout.

**Notes: what changed.**
- Meta removed: the "first week" sentence in Prerequisites, source tags in subsection titles, the "Graded set / Extra practice" lead-in sentences (now unnumbered subsection headings), and the recap paragraph that listed induction errors. T2 no longer refers forward to the induction section.
- Motivation boxes: one for contradiction (no finite list holds every prime, resolved at Euclid by `\qlink`) and one for induction (checking p | n^p − n one n at a time, resolved after Fermat by `\qlink`). The "How to work on a problem" subsection is a guide and has no qbox.
- Every proof is now in numbered `steps` (squeeze, Hungary, Euclid, primes ≡ 3 mod 4, polynomial facts in four named parts, Euler, parity, Tomescu, induction principle with an idea box, Euclid's lemma, binomial lemma, Fermat, lines in four named parts, Mantel, Q_n, towers in seven named steps, nested radical). Euclid's lemma and the binomial lemma are now two named lemmas with their own targets (`lem-euclid`, `lem-binom` unchanged).
- Orientation paragraph expanded (qualifiers, find/prove, restating) and the four moves are tied to ACPS's names (get our hands dirty, make it easier).
- The towers investigation now says concretely why g_k < f_{k+1} cannot carry itself forward (the uncontrolled factor log_n g_k) and why the product G_m works (the recursion G_m(n) = n·G_{m−1}(n!)); the example box warns that n!! means (n!)! here.
- The Q_n investigation now derives c = 1 from both constraints (step needs c ≥ 1, base needs c ≤ 1).
- Added: definitions of perfect square, degree, root, convex polygon, contrapositive (with the n² even example), intermediate value theorem; P&B's indirect method vs reductio ad absurdum; cautions for b = 0 in ACPS 2.3.1, the √4 trap, composite rows of Pascal's triangle (C(4,2) = 6, C(6,3) = 20), and convexity in the polygon proof; a reversibility counterexample (−2 < 1 but 4 > 1); two Shortcuts boxes (contradiction; induction); a second proof of Fermat via inverses.

**New worked examples (ACPS, previously missing).**

| ACPS | Anchor | Notes |
|---|---|---|
| 2.2.2 (AIME 1985) | `ex-aime` | Full solution (answer 401); the book gives a partial solution. |
| 2.2.3 (lockers) | `ex-lockers` | Full solution with divisor-pairing figure. |
| 2.3.1 | `ex-bsquare` | Squeeze proof plus the book's factoring proof. |
| 2.3.2 | `ex-sqrt2` | With the √4 trap. |
| 2.3.3 (Greece 1995) | `ex-greece` | IVT defined at first use. The book says the quadratic "has real roots greater than 1"; the handout assumes one such root, which is all the proof uses. |
| 2.3.4 | `ex-inverse` | Placed after Euclid's lemma, which it uses. |
| 2.3.5 | `ex-polygon` | Convex case proved; figure shows the nonconvex failure; general case points to Week 2 (interior diagonal by strong induction, P&B 29). |
| 2.3.6 | `ex-factorial` | Step valid from n = 4. |
| 2.3.7 | `ex-lines` | Already present. |
| 2.3.10 | `ex-wallis` | Already present; source now labelled. |

ACPS 2.2.1 (Russia 1995) and 2.3.8–2.3.9 finish by strong induction: Week 2.

**Solutions: what changed.** X1 Step 2 now justifies "every distance in (0, 2ρ]" by the intermediate value theorem; X2 and X5 link the well-ordering principle (T2) and binomial theorem (T3); X13 gives the reason for Pascal's rule; X18 writes the dot product as |S||R|cos φ. No problem, step or target removed.

**Problem set.** `pset.tex` unchanged: it is the set posted on Classroom, and its statements were already checked against the book (see Statement checks).

**Computations (`checks/w1new.py`, `checks/w1new2.py` in the scratchpad; all passed).** AIME: max gcd(100 + n², 100 + (n+1)²) over n < 5000 is 401 at n = 200; 40100 = 100·401, 40501 = 101·401; 4(100 + n²) − (2n+1)(2n−1) = 401; max gcd = 4u + 1 for u = 1, 2, 3, 7; the gcd table for u = 1, 2, 3, n = 1..7. Lockers: simulation of 1000 lockers leaves exactly the 31 squares closed; the 10-locker table. b² + b + 1 = a² has only (b, a) = (0, 1) for b < 10⁵. Greece identity Q(x) = P(x²) + (x − 1)(bx² + d) (sympy, difference 0). Inverses mod 7: 1, 4, 5, 2, 3, 6; remainders of 3k: 3, 6, 2, 5, 1, 4. n! > 2^n false for n ≤ 3, true for 4..7. 6·5·11 − 1 = 329 = 7·47. Towers: f_1 < g_1 < f_2 and n·n! < n^n for n = 3..5; (2n)! > 2n² and n! ≥ 2n for n = 3..29. Figures: divisors of 12 and 36; convex pentagon (0, 0.2), (1.3, −0.35), (2.5, 0.35), (2.3, 1.65), (0.7, 1.85) has all turns positive; the dart (0,0), (1,0.8), (2,0), (1,2) is counterclockwise with the only reflex turn at v₂, so v₁v₃ lies outside.

**Not done (open).** ACPS §2.1 worked examples (2.1.1–2.1.9: psychological strategies, mostly puzzles) and ACPS 2.2.4–2.2.8 (LMO 1988, Putnam 1983, Putnam 1991, Leningrad 1988, Putnam 1990) are not in the handout; the book gives only partial solutions, and several finish with later topics (monovariants, Week 5; linear algebra; polynomials, Week 14). ACPS §2.3 exercises (2.3.11–2.3.33) are not yet mapped to the graded set, extra practice or later weeks. Acceptance: each listed item gets an anchor or a named later week in this audit.

**Build and checks (2026-12-11).** `python3 -B scripts/ink_figures.py src/week01/notes.tex` (12 inked figures, 25 pages) and `.../solutions.tex` (2 figures, 10 pages); PDFs copied to `week01/`, `src/week01/*.pdf` deleted. A plain draft compile found one 0.6 pt overfull line in the Q_n investigation (fixed by displaying the step inequality). Page review at 80 DPI of every notes page and solutions pp. 1–2 found and fixed: the ring around 6 in the divisor figure was rendered filled and hid the digit (now an inked circle); a lone end-of-proof mark at the top of a page after the polygon proof; the Hungary proof list split across pages 2–3 (`check_handout.py` split-list). Divisor and polygon figures inspected at 240 DPI: labels clear, ring hollow, dotted v₁v₃ visible under the shaded triangle. Final results: `check_handout.py src/week01/{notes,solutions,pset}.tex week01`: 0 findings; `check_ink.py src/week01`: 0 findings; `verify_all.py src/week01`: 3 packets, 0 findings.

**Cold-read against the review rubric.** (1) Discovery arc: PASS for the contradiction and induction subsections (qbox, then the idea, then the theorem, then the proof); the orientation subsection is a guide without a qbox. (2) Figures: PASS; new figures for divisor pairing and the polygon failure; no five-page stretch without a figure. (3) qboxes: PASS (one question mark at most, no jargon, each resolved by `\qlink`). (4) Inline proofs and self-containment: PASS; IVT, convexity, degree, root, perfect square and contrapositive are defined where first used; the one forward pointer is the Week 2 interior-diagonal fact, stated as a limit of the proof. (5) Layout: PASS after the fixes above. (6) Automated gate: PASS (0 findings).

## Motivation boxes and prose rules (2026-12-11)

- Carried over from aoyun2/berkeley: no locked formats, Motivation boxes that give the reason an idea exists (with its history where that is clearest), no metaphors or metonyms, the prose-tells rules (`standards/prose-tells.md`, `standards/prose/`), hints only for hard problems. Recorded in `standards/handout-standard.md`.
- Rewrote both Motivation boxes: contradiction (Euclid's proof that the primes never run out, about 300 BC) and induction (Maurolico 1575, Pascal 1654). Replaced "repeated by hand" with a literal statement and moved the induction `\qlink` to the sentence that answers the box.
- `python -B scripts/ink_figures.py src/week01/notes.tex`, then `python -B scripts/verify_all.py`: 4 packets, 0 findings.

## Solutions rewrite (2026-12-11)

- 2026-12-11: solutions rewritten to the no-fixed-template rule. All 26 solutions (X1–X26) rewritten from the uniform `\idea` + `steps` shape into prose, displays, case lists and short paragraphs as each problem needs; the reason for a method is stated where it is not obvious (X1 choice of the sphere, X2 weighted average, X3 double root at −1, X6 cancelling the largest terms, X10 interval-by-interval construction, X19 removing a triangle, X20 choice of the deleted row). No bold-label steps, no `\idea` lines. Targets, `\xlink`s and both figures kept; no answer changed.
- Added: X8 direct proof (H_{2n} − H_n), X17 direct proof (odd and even factors of (2n)!), X18 example showing an even number of points fails, X13 check f(2) = 4, X23 the matrices A_1 and A_2, X25 100117 = 53·1889, X22 check against |R_3|, |R_4|. X15 now names the Jordan curve theorem and builds the closed path as a sequence of edges.
- Layout: X6 and X19 split into two unbreakable blocks (`probcont`, defined in the solutions preamble) to remove half-empty pages 3 and 8.
- Verified (sympy/fractions, scratchpad `w1sol.py`): X3 factorization and 10^{2^n} | a_n + 1 for n ≤ 4; X1 radius 0.787a at b = 7a/8; X5 bounds for n < 60 and failure for n ≤ 5; X8, X13, X16, X17, X24 identities for n < 30–40; X25/X26 divisibility and differences for k < 8; X22 |R_n| = |O_n| = 7n² + 4n + 1 for 3 ≤ n ≤ 10 and the missing squares of O_1, O_2.
- Commands: `python -B scripts/ink_figures.py src/week01/solutions.tex` (11 pages), PDF copied to `week01/`, `src/week01/*.pdf` deleted; `python -B scripts/verify_all.py`: 4 packets, 0 findings. Pages reviewed at 70 DPI: no overflow or half-empty pages. `scripts/check_prose.py` does not exist in this repository, so the declauding linter was not run.

## Berkeley Standards & Pink Theme Sync (2026-12-14)

- **Standards & templates synced from `aoyun2/berkeley`:** Updated `CLAUDE.md`, `standards/handout-standard.md`, `standards/review-rubric.md`, `templates/handout.sty`, `templates/berkeleypink.sty`, `templates/LICENSE-pink.txt`, `templates/handout.tex`, and `templates/solutions.tex`; aligned `standards/writing-core.md` strictly as 5 rules for how to think about writing packets, removed obsolete `standards/prose-tells.md` and `standards/prose/`, and aligned `scripts/check_handout.py` with Berkeley's objective-only layout/ink/cutoff/hygiene checks (plus 3-arg `\xlink` verification). Moved `probcont` from `src/week01/solutions.tex` into `templates/handout.sty`.
- **Week 1 polish (`notes.tex`, `solutions.tex`):** Defined `prime` on first use in `T4`; removed `qbox` and `ideabox` frames from `§2.2` and `§2.3`, folding motivation and proof ideas directly into running prose; eliminated remaining personification/filler and the forward reference to Fermat's little theorem in `§2.3` opener; tightened Fig. 2 caption (`notes.pdf` p.4) to clear a caption widow; moved the exponential tower in `X14` and the long sum-inequality in `X6` into display math so Pink boxes have zero right-margin overflow (`notes.pdf` pp. 24–25) and no dense prose wall (`solutions.pdf` p. 3). Graded `pset.tex` statements were left untouched.
- **Cold-read rubric status (`standards/review-rubric.md`):** Story PASS; Picture, idea, proof PASS; Language PASS; Complete PASS; Layout & Cutoffs PASS (all 27 pp. of `notes.pdf`, 2 pp. of `pset.pdf`, and 11 pp. of `solutions.pdf` inspected via 96 DPI contact sheets after final edit); Automated Gate PASS (`python -B scripts/verify_all.py --report`: 4 packets checked, 0 findings; `python -B scripts/check_handout.py src/week01 week01`: 0 findings; `inkDPI >= 601` across all 15 figures).
- **Goal-and-leverage revision (2026-12-14):** Rewrote `standards/writing-core.md` and `§2.1`–`§2.3` openings in `src/week01/notes.tex` to lead with leverage and cut filler; rebuilt `week01/notes.pdf` (27 pp., 12 figs @601 DPI), inspected pp. 2, 5, 11 at 96 DPI, and passed `verify_all.py --report` (4 packets, 0 findings) and `check_handout.py` (0 findings).

## 2026-12-22: openings and transitions rewritten; topic notes added

- Every section opening and transition was written again from its own topic: the investigation as the part a book leaves out, contradiction from Euclid's list of all primes, induction from the sum of the first 99 odd numbers, and each of the five ways from the situation in which it is needed. No problem, example, proof, figure or trap was removed or changed.
- `standards/topic-notes.md` is new (the idea and the way of teaching for each week); `writing-core.md` and `voice-anchors.md` were carried over from `aoyun2/berkeley` and adapted.
- Commands: `python -B scripts/ink_figures.py src/week01/notes.tex`; `python -B scripts/verify_all.py src/week01` (0 findings after removing the built PDF from `src/`). No independent cold read has been done on this version.

## 23 December 2026: rebuilt on the current Berkeley standards

Aaron: "Putnam totally doesnt use the standards of berkeley. The figures are not right and neither is the writing."

- Cause: the writing core of this repository required every worked problem to separate investigation and proof, so all examples had the same form and most said the same thing twice. The rule is replaced. `handout.sty`, `figure-ink.sty` and `check_handout.py` were older copies; they now match Berkeley apart from the link macros, `probcont` and the link check. The preamble no longer overrides arrow tips, axis styles or `\S`.
- Text: Sections 2-4 written again (Working on a problem; Contradiction; Induction). All 19 examples, all 41 problems, every theorem and every link target are kept. The solution of Greece 1995 is now direct, and the remark on contrapositive uses Tomescu and sqrt 2.
- Added: area proof for sqrt 2, three quick exercises with answers in `solutions.tex`.
- Figures: new are 4·6 dots as 5²−1, multiples near 30, b²+b+1 dots, area figure for sqrt 2 (a=17, b=12), Q(x)=x⁴−5x²+x+3 with u=2, odd-number squares, multiplication by 3 mod 7, 1/Q_n²−3n, R_m for N=6, horses. Replaced: induction chain, plot of the step condition for c, plot of R_2 against N. Redrawn: divisor pairs, Tomescu, Pascal, lines, polygon, Mantel.
- Computed: 1/Q_n²−3n = 1, 1.1111, 1.24, 1.3747, 1.5120, 1.6506, 1.7901, 1.9300, 2.0703, 2.2109 for n = 1..10; R_2..R_6 for N=6: 2.5885, 3.3503, 3.7414, 3.4996, 2.4495; Q(2)=1, Q(−2)=−3; max of d_n for n < 3000 is 401; step condition for general c expanded with sympy.
- Checks: `verify_all.py` 0 findings; every page viewed at 100 DPI and compared with Math 110 week 1; changed figures viewed at 240 DPI. No independent reader has read the new text.
- Leakage: no graded problem is solved or hinted at in the notes, the quick exercises or the solutions.

## 23 December 2026, second revision: the search in front of the reader

Aaron: "This doesnt go through the problem solving process at all"; "The idea is by bounding the number strictly between two squares it cannot be a square and bounding is a very useful tool"; "all of training for olympiads is connecting tools/ideas/tricks/lemmas/theorems to ideas in the problem statement".

Sections 2-4 were written again around ideas and the words that lead to them (bounding, pairing, elimination; infinitely many, no solution, integer coefficients, has a real root; for every n, exactly one, no n, the step fails). Every example goes from the statement to the tool, with the attempts that stop. New small examples: n^2+n+7 is a square only for n = 1, 6 (checked to 10^4); product of the divisors of 12; r = 2 in Tomescu; n^k - n for k = 2..6. New figure: gap between 4^2 and 5^2. The boxes at the end of sections begin with the words of the problem. All examples, problems and targets kept; solutions unchanged. Checks: verify_all 0 findings, pages viewed at 100 DPI. No independent reader.

Later the same day `solutions.tex` was revised in the same way: 20 of the 26 extra-practice solutions now begin with how the idea is found (small cases, where the numbers in the statement come from, why the largest or the outermost object is chosen). The proofs did not change. X10 and X18 are split over two boxes so that they break across pages. Checked: first terms and sums in X3 and X24 by computation; `check_handout.py` 0 findings; all pages viewed.
