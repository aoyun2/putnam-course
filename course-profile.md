# Course profile: Olympiad and Putnam Problem Solving

- **Student:** Aaron Xiong (self-study; graded by Claude as instructor).
- **Dates:** 28 December 2026 to 4 September 2027 (35 weeks; the finals week 10–16 May 2027 has no work). On 28 Dec 2026 Aaron pushed the whole course back one week: Week 1 runs 28 Dec–3 Jan, the Week 2 materials stay posted with the set due 10 Jan, and every test, mock contest and the final moved one week later. The course was paused for Aaron's December 2026 finals and restarted on 21 December; three pairs of related weeks were merged (1 Dec 2026), and on 2 Dec 2026 Aaron chose to split the merged linear and abstract algebra week back into two, moving the final to 28 August. Afterwards, weekly past-problem sets until the Putnam in December 2027.
- **Syllabus:** `src/syllabus.tex` (version of 18 Nov 2026). The schedule table there is the topic sequence.
- **Goal:** a top-100 finish on the Putnam.
- **Sources:** Gelca and Andreescu, *Putnam and Beyond* (main text); Zeitz, *The Art and Craft of Problem Solving*; Engel, *Problem-Solving Strategies*; for each area the books listed in the syllabus; past Putnam, USAMO, IMO and IMO Shortlist papers. The books are Aaron's private copies on the course's private artifact; they are never committed to this repository.
- **Prerequisites:** calculus through multivariable calculus; proofs at the level of a first proof-based course.
- **Assessment:** weekly problem sets (due Sunday 11:59 pm, Pacific), Monday quizzes (60 minutes, 3 problems, Putnam scale), unit tests and monthly mock contests (3 hours, 6 problems), final mock Putnam. Weights: problem sets 35, quizzes 20, unit tests and mock contests 30, final 15.
- **Submission:** Google Classroom, through the bridge on the `classroom` branch.
- **Publication restrictions (handout standard 5b):**
  - `publish_solutions`: extra practice — true, published with the handout (it is not graded, so the syllabus rule on reading solutions does not apply). Graded problems (problem sets, quizzes, tests, mock contests) — only after Aaron's work on them has been graded. Recorded 24 Nov 2026, when Aaron asked for this course to follow the Berkeley handout conventions, which publish a solutions file with each handout.
  - Quizzes, tests and mock contests stay on the private artifact until they are given.
  - No books, scans or long excerpts on `main`.
- **Author line:** `\author{Aaron Xiong}` on every document.

## Canonical Notation

| Concept | Canonical LaTeX | Avoid |
| --- | --- | --- |
| Number sets | `\NN = \{1,2,3,\dots\}` (write `\ZZ_{\ge 0}` when including `0`), `\ZZ`, `\QQ`, `\RR`, `\CC` | ambiguous `\NN` including `0` |
| Divisibility & gcd | `d \mid x`, `d \nmid x`, `\gcd(a,b)` | bare `|` for divisibility |
| Modular arithmetic | `a \equiv b \pmod{m}` | `a = b \mod m` |
| Absolute value, floor, ceiling | `\abs{x}`, `\lfloor x \rfloor`, `\lceil x \rceil` | raw `|x|` when `\abs{x}` is available |
| Binomial coefficients | `\binom{n}{k}` | `C(n,k)`, `{n \choose k}` |
| Graphs | vertex set `V(G)`, edge set `E(G)`, degree `\deg(v)` | `d(v)` when `d` is also distance or a divisor |
