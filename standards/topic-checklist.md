# Topic checklist

Every result, technique and standard trick the course must teach, by week. A week's handout covers every item listed for that week: statement or definition, proof or derivation, a worked example, and its traps (handout standard). The week's `audit.md` lists each item with the anchor where the handout covers it.

The list is not closed. When a week's sources (each cited section, its worked examples and its exercises) use a named result, technique or trick that is not listed, add it here under that week and cover it in the handout. When a later week needs a result from an earlier week that the earlier handout did not cover, add it to the later handout's "Facts used from earlier weeks" with a full proof, and add it here.

Every worked example and every exercise of a cited section is used: worked examples in the handout; exercises in the graded set, the extra practice, or a named later week (listed under that week as "Deferred exercises").

Sources in brackets are where the item appears in the course books; P&B sections are given for every section of *Putnam and Beyond*, so that every section is assigned to a week.

## Unit 1: Methods of proof and strategies

**Week 1. Contradiction; ordinary induction** [P&B 1.1, 1.2; ACPS 1–2; Engel 8]
- Problem-solving process: orientation, investigation and argument, the four starting strategies, strategy/tactic/tool, crux move
- Negation of quantified and compound statements; contradiction; contrapositive
- Euclid's theorem; primes in a residue class by Euclid's method (≡ 3 mod 4)
- Difference divisibility for integer polynomials; finitely many roots
- Rational roots and parity
- Induction principle and its proof from well-ordering; writing an induction proof
- Five ways to find the inductive step: P(k) inside P(k+1), choosing the variable, remove a piece, strengthening, generalizing
- Euclid's lemma, p | C(p, j), Fermat's little theorem by induction; Mantel's theorem
- Induction errors: smallest case of the step, missing base case, step valid only from some point, circular step, two variables
- Open (sweep of 2 Dec 2026), to add before the restart on 21 Dec:
  - P&B 1.2 worked example (5th Putnam): iterated powers f_m(n) < n!!⋯! < f_{m+1}(n), three combined inductions with a strengthening
  - P&B exercises 5, 11, 13, 21, 22 (not yet in the graded set or extra practice)
  - Engel 8 problems other than 1, 2, 5, 8, 12, 13, 25: assign to Week 1 or Week 2 extra practice, or defer by topic (e.g. 8.6, IMO 1988, to Week 22)

**Week 2. Strong induction; forward–backward induction; recursion** [P&B 1.2; ACPS 2.3–2.4; Engel 8]
- Strong induction; induction with several base cases
- Forward–backward (Cauchy) induction; AM–GM by Cauchy induction
- Induction on two variables; induction on structures (trees, sets)
- Defining objects recursively; proving properties of recursively defined sequences
- P&B 1.2 strong-induction example (24th Putnam: increasing f with f(2) = 2, f(mn) = f(m)f(n) for coprime m, n); multiplicative functions defined; Erdős's theorem on increasing multiplicative functions (statement)
- Fibonacci numbers by induction: Binet's formula, the matrix form, Cassini's identity, F_m | F_n when m | n, gcd(F_m, F_n) = F_gcd(m,n), Zeckendorf representation (P&B 23); Engel 8 intro identities 1–15

**Week 3. Pigeonhole principle** [P&B 1.3; ACPS 3.3; Engel 4]
- Basic and generalized (strong) forms; averaging form
- Choosing boxes: residues, pairs summing to a constant, intervals, subsets of a grid
- Erdős–Szekeres theorem on monotone subsequences
- Dirichlet's approximation theorem; pigeonhole on fractional parts
- Infinite pigeonhole principle

**Week 4. Extremal principle; ordered sets; infinite descent** [P&B 1.4, 5.1.2; ACPS 3.2; Engel 3]
- Choosing a maximal or minimal object; well-ordering arguments
- Partial and total orders; chains and antichains; Dilworth's and Mirsky's theorems (statement and proof)
- Fermat's infinite descent; √2 and x⁴ + y⁴ = z² by descent

**Week 5. Invariants and monovariants; coloring proofs** [P&B 1.5; ACPS 3.4; Engel 1–2]
- Invariants (parity, sums, products, residues); monovariants and termination of processes
- Coloring proofs and tiling problems (checkerboard and more general colorings)
- Semi-invariants for games and algorithms

## Unit 2: Number theory I

**Week 6. Divisibility** [104 NT 1; NTSEP 1; P&B 5.2.1–5.2.2]
- Divisibility rules, division algorithm, gcd and lcm, Euclidean algorithm, Bézout's identity
- Unique factorization; infinitely many primes; Bertrand's postulate (statement and use)
- Representation in base b; digit sums and divisibility tests

**Week 7. Modular arithmetic** [104 NT 1; P&B 5.2.3–5.2.6; H&W 5–6]
- Congruences, inverses, complete and reduced residue systems
- Fermat's little theorem, Euler's theorem, Wilson's theorem; Euler's totient function (formula)

**Week 8. CRT; linear Diophantine equations; factoring; floor** [104 NT 1; NTSEP; P&B 5.1.3, 5.2.7, 5.3.1–5.3.2]
- Chinese remainder theorem (construction and uniqueness)
- Linear Diophantine equations; the Chicken McNugget (Frobenius coin) theorem for two coins
- Pythagorean triples (parametrization)
- Factoring tricks: Simon's favorite factoring trick, sums and differences of powers, Sophie Germain identity
- Floor function identities (Hermite's identity), Legendre's formula for v_p(n!)

**Week 9. Lifting the exponent; integer sequences** [104 NT; PFTB 4; P&B 5.1.1]
- Lifting the exponent lemma (odd p and p = 2)
- Lucas's theorem; Kummer's theorem; Wolstenholme's theorem
- Zsigmondy's theorem (statement and use)
- Integer-valued sequences and functions; integrality of recursively defined sequences

## Unit 3: Combinatorics I

**Week 10. Bijections; double counting; binomial coefficients** [Path 1–4; P&B 6.1.1, 6.2.1, 6.2.3; 102]
- Sum and product rules; counting sets; stars and bars; multinomial coefficients
- Bijective proofs; double counting; counting strategies (complement, case splits, symmetry)
- Binomial identities: Pascal, Vandermonde, hockey stick, absorption, alternating sums
- Lattice paths; Catalan numbers (ballot problem, reflection principle, and the main bijections: Dyck paths, parenthesizations, triangulations, binary trees)

**Week 11. Inclusion–exclusion; permutations; probability** [Path 6; P&B 6.1.2, 6.2.4, 6.3; Engel 5]
- Inclusion–exclusion; derangements; surjections and Stirling numbers of the second kind
- Permutations: cycle decomposition, sign, inversions, fixed points; Stirling numbers of the first kind
- Burnside's lemma (counting under symmetry)
- Probability: equally likely cases, conditional probability, independence, relations among probabilities, geometric probability
- Expected value; linearity of expectation; indicator variables; expected-value recurrences; random walks and the gambler's ruin

**Week 12. Recurrences; generating functions** [Path 5, 8; P&B 6.2.2, 3.1.2]
- Linear recurrences with constant coefficients (characteristic equation, repeated roots, inhomogeneous terms); Fibonacci identities
- Ordinary and exponential generating functions; roots-of-unity filter
- Catalan numbers by generating functions; Bell numbers
- Integer partitions: Ferrers diagrams, conjugation, Euler's odd-parts/distinct-parts theorem, generating functions for partitions

## Unit 4: Algebra I

**Week 13. Identities and inequalities** [P&B 2.1; PFTB 1–2; Engel 7]
- Identities and substitutions; x² ≥ 0 and sums of squares (SOS)
- Cauchy–Schwarz (Engel form/Titu's lemma), Hölder, Minkowski, triangle inequality
- AM–GM (weighted), power means, Bernoulli, Young
- Rearrangement, Chebyshev's sum inequality, Schur, Muirhead, majorization and Karamata
- Jensen's inequality (convexity defined here); tangent line trick; smoothing; Abel summation

**Week 14. Polynomials I** [P&B 2.2.1–2.2.3; Engel 10]
- Division algorithm, remainder and factor theorems; roots and multiplicities; roots and the derivative
- Vieta's formulas; symmetric polynomials and Newton's identities
- Lagrange interpolation; finite differences and polynomials taking integer values
- Rational root theorem; integer polynomials (a − b | P(a) − P(b))

**Week 15. Polynomials II; complex numbers and trigonometry** [P&B 2.2.4–2.2.6, 4.2; PFTB 11–12]
- Location of zeros (bounds, Descartes' rule of signs, Rolle); irreducibility (Gauss's lemma, Eisenstein's criterion, mod p reduction)
- Chebyshev polynomials
- Complex numbers: Euler's formula, de Moivre, roots of unity, cyclotomic polynomials
- Trigonometric identities, trigonometric substitutions, telescoping sums and products in trigonometry

## Unit 5: Analysis I

**Week 16. Sequences and series** [P&B 3.1; Engel 9]
- Searching for a pattern; linear recursive sequences
- Limits: squeeze, monotone convergence, Bolzano–Weierstrass, Cauchy sequences, lim sup and lim inf, Stolz–Cesàro
- Series: comparison, ratio, root, integral and alternating tests; Abel and Dirichlet tests; rearrangements
- Telescoping sums and products

## Unit 6: Geometry I

**Week 17. Angles** [EGMO 1; GR 1]
- Angle chasing, cyclic quadrilaterals, the inscribed angle theorem, tangents, directed angles mod 180°
- Similar triangles; the incenter/excenter lemma; Miquel's theorem; the Simson line

**Week 18. Power of a point; concurrence; centers** [EGMO 2–4; GR 1–2]
- Power of a point, radical axis and radical center
- Ceva and Menelaus (with trigonometric forms); triangle centers, Euler line, nine-point circle
- Law of sines and law of cosines; Stewart's theorem; areas (Heron, the sine formula)

**Week 19. Similarity transformations; coordinates and vectors** [EGMO 4, 10; GR 4; P&B 4.1.1–4.1.2, 4.1.6]
- Ptolemy's theorem and inequality; spiral similarity; homothety
- Vectors, dot and cross products, coordinates of lines and circles, the shoelace formula
- Isogonal conjugates and symmedians

## Unit 7: Number theory II

**Week 20. Valuations; orders; primitive roots** [104 NT; NTSEP; H&W 6]
- p-adic valuations, the ultrametric inequality
- Orders modulo n; primitive roots and when they exist; the structure of (Z/pZ)*
- Primes dividing values of polynomials (Schur's theorem); prime divisors of cyclotomic values; infinitely many primes ≡ 1 mod n
- Hensel's lemma

**Week 21. Quadratic residues** [104 NT; H&W 6; PFTB 19]
- Quadratic residues, Euler's criterion, Legendre and Jacobi symbols, quadratic reciprocity
- Primes ≡ 1 mod 4 (−1 is a residue); Fermat's theorem on sums of two squares; Thue's lemma; Gaussian integers

**Week 22. Diophantine equations** [NTSEP 8; H&W 14; 104 NT; P&B 5.3.3–5.3.4]
- Pell's equation (fundamental solution, all solutions); continued fractions
- Vieta jumping
- General methods: modular obstructions, size and bounding, factoring, descent

**Week 23. Arithmetic functions** [NTSEP; H&W 16]
- Multiplicative functions, τ, σ, φ, Dirichlet convolution, Möbius inversion; perfect numbers

## Unit 8: Combinatorics II

**Week 24. Graph theory** [Diestel 1, 2, 4, 5; P&B 6.1.4]
- Paths, cycles, trees, bipartite graphs, Euler circuits, Hamiltonian cycles (Dirac's theorem)
- Euler's formula for planar graphs
- Matchings, Hall's theorem, König's theorem; graph coloring; tournaments (Rédei's theorem)

**Week 25. Games and processes** [Engel 1, 13; 102]
- Invariants and monovariants in games and processes
- Winning and losing positions; Nim and the Sprague–Grundy theorem; strategy stealing; pairing and symmetry strategies

**Week 26. Extremal combinatorics** [Diestel 7, 9; P&B 6.1.5; PFTB]
- Turán's theorem; Ramsey's theorem and bounds; Schur's theorem; van der Waerden's theorem (statement)
- Sperner's theorem, the LYM inequality, Erdős–Ko–Rado
- The probabilistic method (basic form; alterations; Lovász local lemma)

**Week 27. Linear algebra method; constructions; combinatorial geometry** [PFTB 10, 13; 102; P&B 6.1.3]
- Rank arguments over R and F₂; the polynomial method
- Construction problems
- Combinatorial geometry: convex hull, general position, Helly's theorem, Pick's theorem, the Sylvester–Gallai theorem

## Unit 9: Linear and abstract algebra

**Week 28. Linear algebra; groups and rings; functional equations** [P&B 2.3, 2.4, 3.4.1; Engel 11]
- Matrix operations, determinants (Vandermonde, circulant, block, tridiagonal), inverses, linear systems
- Vector spaces, bases, rank, trace; eigenvalues and eigenvectors; Cayley–Hamilton; Perron–Frobenius
- Binary operations; groups, subgroups, Lagrange's theorem, orders of elements; rings and fields; finite fields
- Functional equations: substitutions, injectivity and surjectivity, Cauchy's equation, fixed points

## Unit 10: Analysis II

**Week 29. Limits, continuity and derivatives** [P&B 3.2.1–3.2.6]
- Limits of functions; continuity; uniform continuity; the intermediate value property; Darboux's theorem
- Derivatives; L'Hôpital's rule; Rolle, Lagrange and Cauchy mean value theorems
- Convex functions

**Week 30. Integrals** [P&B 3.2.7–3.2.10, 4.1.5]
- Indefinite and definite integrals; integration tricks (symmetry substitution x → a + b − x, differentiation under the integral sign)
- Riemann sums; improper integrals; the Gamma and Beta functions; Wallis's product; Stirling's formula
- Inequalities for integrals; integrals in geometry (areas, volumes, arc length)

**Week 31. Series of functions; multivariable calculus; differential equations** [P&B 3.2.11, 3.3, 3.4.2–3.4.4]
- Taylor series with remainder; power series; Fourier series; irrationality of e and π
- Partial derivatives, Lagrange multipliers; multiple integrals, change of variables, Fubini; Green's, Stokes' and the divergence theorems
- First- and higher-order ODEs; problems solved with ODE techniques

## Unit 11: Geometry II

**Week 32. Inversion** [EGMO 8; GR 5]

**Week 33. Complex numbers and barycentric coordinates** [EGMO 6–7]

**Week 34. Projective geometry; conics; three dimensions** [EGMO 9; GR 6; P&B 4.1.3–4.1.4; Prasolov]
- Cross-ratio, harmonic conjugates, poles and polars; Desargues, Pappus, Pascal, Brianchon
- Conics and other plane curves; coordinate geometry in three and more dimensions
