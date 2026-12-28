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
- P&B 1.2 worked example (5th Putnam 1942): towers against iterated factorials (strengthening to a product; hypothesis used at n!)
- Exercises (all of P&B 1.1–1.2 up to strong induction and the Engel 8 problems placed here): graded set and extra practice X1–X26; Engel 8.20 (any square removed from a 2^n × 2^n board) generalizes graded Problem 11 and is added to the extra practice after the set is graded, together with ACPS 2.3.34 (the same statement for a 2^1999 board)

**Week 2. Strong induction; forward–backward induction; recursion** [P&B 1.2; ACPS 2.3–2.4; Engel 8]
- Strong induction; induction with several base cases
- Forward–backward (Cauchy) induction; AM–GM by Cauchy induction
- Induction on two variables; induction on structures (trees, sets)
- Defining objects recursively; proving properties of recursively defined sequences
- P&B 1.2 strong-induction example (24th Putnam: increasing f with f(2) = 2, f(mn) = f(m)f(n) for coprime m, n); multiplicative functions defined; Erdős's theorem on increasing multiplicative functions (statement)
- Fibonacci numbers by induction: Binet's formula, the matrix form, Cassini's identity, F_m | F_n when m | n, gcd(F_m, F_n) = F_gcd(m,n), Zeckendorf representation (P&B 23); Engel 8 intro identities 1–15
- Josephus problem (recursion on n); the Thue–Morse sequence
- Strategies (ACPS 2.4): draw a picture, recast the problem, change the point of view; working backwards (Engel 14.3)
- Deferred exercises: P&B 23, 24 (after strong induction); Engel 8.10, 8.11, 8.14, 8.15, 8.19, 8.22, 8.24, 8.27, 8.29, 8.34, 8.39 (strong induction, recursions and Fibonacci-type sequences)
- Added on 28 Dec 2026 from the sweep of the cited sections: every simple polygon has an interior diagonal and a triangulation (Engel 8.10(a),(b), P&B 29), and the angle sum 180(n − 2) for simple polygons (the Week 1 convex case extended); the 3-coloring of a triangulation (ACPS 2.3.9) and the gallery theorem ⌊n/3⌋ (Chvátal, Fisk; ACPS 2.2.23, 2.4.3); a tree with n vertices has n − 1 edges; the P&B 1.2 Cauchy-induction example (Bușneag–Maftei: Σ 1/(1 + a_i) ≥ n/(1 + GM) for a_i ≥ 1); Russia 1995 (ACPS 2.2.1, 2.3.8); the tiling interpretation of F_n and the addition formula F_{m+n} = F_{m+1}F_n + F_mF_{n−1}; continued-fraction convergents F_{n+1}/F_n; Prouhet's equal power sums for the Thue–Morse split; the monk (ACPS 2.1.2) and ACPS 2.4.1, 2.4.2, 2.4.4, 2.4.5 with 2.4.17, 2.4.6; Engel 14.17 and 14.20 (working backwards; a reversible rule on finitely many states is periodic)
- Exercises of the cited sections, all placed: P&B 25–32 (graded or extra practice); ACPS 2.3.11–2.3.35 and 2.4.7–2.4.29 (extra practice, or deferred below); Engel 14.17–14.21 (handout and extra practice). Engel identity 15(a) is misprinted in the book (Σ 1/F_n); the handout proves Σ 1/F_{2^k} = 4 − α

**Week 3. Pigeonhole principle** [P&B 1.3; ACPS 3.3; Engel 4]
- Basic and generalized (strong) forms; averaging form
- Choosing boxes: residues, pairs summing to a constant, intervals, subsets of a grid
- Erdős–Szekeres theorem on monotone subsequences
- Dirichlet's approximation theorem; pigeonhole on fractional parts
- Infinite pigeonhole principle
- Pigeonhole in geometry (partitioning a region); digit constructions (a multiple of n written with 0s and 1s); eventually periodic finite-state sequences
- Kronecker's theorem: {nα} is dense in [0, 1) for irrational α
- König's infinity lemma (an infinite, locally finite tree has an infinite path)

**Week 4. Extremal principle; ordered sets; infinite descent** [P&B 1.4, 5.1.2; ACPS 3.2; Engel 3]
- Choosing a maximal or minimal object; well-ordering arguments
- Partial and total orders; chains and antichains; Dilworth's and Mirsky's theorems (statement and proof)
- Fermat's infinite descent; √2 and x⁴ + y⁴ = z² by descent
- Greedy algorithms; Egyptian fractions (every positive rational is a sum of distinct unit fractions)
- Knaster–Tarski fixed point theorem for monotone set maps; Helly's theorem for intervals on a line (stabbing intervals)
- A height function on rationals (finitely many rationals of bounded height); discrete intermediate value property (integer quantities changing by at most 1)

**Week 5. Invariants and monovariants; coloring proofs** [P&B 1.5; ACPS 3.4; Engel 1–2]
- Invariants (parity, sums, products, residues); monovariants and termination of processes
- Coloring proofs and tiling problems (checkerboard and more general colorings)
- Semi-invariants for games and algorithms
- Symmetry as a tactic (ACPS 3.1): geometric and algebraic symmetry; symmetric configurations and symmetric strategies
- Tiling arguments: checkerboard and multi-color colorings, roots-of-unity weights, Klein four-group colorings; de Bruijn's brick theorems; a rectangle tiled by rectangles each with an integer side has an integer side; knight's tours
- Deferred exercises (from Week 2): ACPS 2.3.31 (BAMO 2006, gray squares die out within n steps; a monovariant), ACPS 2.4.29 (marbles on a circular track; collisions as passing through)

## Unit 2: Number theory I

**Week 6. Divisibility** [104 NT 1; NTSEP 1; P&B 5.2.1–5.2.2]
- Divisibility rules, division algorithm, gcd and lcm, Euclidean algorithm, Bézout's identity
- Unique factorization; infinitely many primes; Bertrand's postulate (statement and use)
- Representation in base b; digit sums and divisibility tests
- Irrationality of √n for non-square n; Mersenne and Fermat numbers (gcd of Fermat numbers); Niven numbers; Bonse's inequality (statement)
- The sum of reciprocals of primes diverges; Chebyshev's bounds on π(x); the prime number theorem (statement)
- Decimal expansions: terminating and repeating decimals, the period of 1/p equals the order of 10 mod p; Bachet's weights (balanced ternary)

**Week 7. Modular arithmetic** [104 NT 1; P&B 5.2.3–5.2.6; H&W 5–6]
- Congruences, inverses, complete and reduced residue systems
- Fermat's little theorem, Euler's theorem, Wilson's theorem; Euler's totient function (formula)
- Carmichael numbers and Korselt's criterion; Fermat pseudoprimes
- Deferred exercises (from Week 2): ACPS 2.3.19 (properties of congruence notation), ACPS 2.3.20 (inverses modulo m in the reduced residue system)

**Week 8. CRT; linear Diophantine equations; factoring; floor** [104 NT 1; NTSEP; P&B 5.1.3, 5.2.7, 5.3.1–5.3.2]
- Chinese remainder theorem (construction and uniqueness)
- Linear Diophantine equations; the Chicken McNugget (Frobenius coin) theorem for two coins
- Pythagorean triples (parametrization)
- Factoring tricks: Simon's favorite factoring trick, sums and differences of powers, Sophie Germain identity
- Floor function identities (Hermite's identity), Legendre's formula for v_p(n!)
- Beatty's theorem (complementary Beatty sequences)
- Perfect powers: squares and cubes modulo small numbers; no perfect power strictly between consecutive powers; integer points under a curve (floor sums)
- Deferred exercises (from Week 2): ACPS 2.4.21 (Σ⌊ai/b⌋ = Σ⌊bj/a⌋ for coprime a, b; lattice points under a line), ACPS 2.4.27 (distinct terms of (1 + x^7 + x^13)^100; exponents 7a + 13b)

**Week 9. Lifting the exponent; integer sequences** [104 NT; PFTB 4; P&B 5.1.1]
- Lifting the exponent lemma (odd p and p = 2)
- Lucas's theorem; Kummer's theorem; Wolstenholme's theorem
- Zsigmondy's theorem (statement and use)
- Integer-valued sequences and functions; integrality of recursively defined sequences
- The Frobenius identity (a + b)^p ≡ a^p + b^p mod p and (x − 1)^p = x^p − 1 over F_p; sums of powers modulo p; harmonic sums modulo p; 2^{n−1} ≡ −1 mod n has no solution n > 1
- H_n = 1 + 1/2 + ⋯ + 1/n is never an integer for n > 1; non-integrality of similar harmonic-type sums

## Unit 3: Combinatorics I

**Week 10. Bijections; double counting; binomial coefficients** [Path 1–4; P&B 6.1.1, 6.2.1, 6.2.3; 102]
- Sum and product rules; counting sets; stars and bars; multinomial coefficients
- Bijective proofs; double counting; counting strategies (complement, case splits, symmetry)
- Binomial identities: Pascal, Vandermonde, hockey stick, absorption, alternating sums
- Lattice paths; Catalan numbers (ballot problem, reflection principle, and the main bijections: Dyck paths, parenthesizations, triangulations, binary trees)
- Compositions (into parts 1 and 2, Fibonacci count; into parts at least 2); k-subsets with no two consecutive elements, C(n−k+1, k)
- Multinomial (Mississippi) formula; Chu–Vandermonde identity
- Encodings (ACPS 6.2): balls in urns, information management; Fubini's principle (counting in two ways, Path 7)
- Young tableaux and the hook length formula
- Regions formed by lines and by chords of a circle (Moser's circle problem); parking functions ((n + 1)^{n−1})
- Catalan objects: plane trees, non-crossing chords, stair-step tilings, coin stacks; the central binomial series (1 − 4x)^{−1/2}
- Deferred exercises: Engel 8.31 (regions cut by lines and by chords)
- Deferred exercises (from Week 2): ACPS 2.4.16 (cubes colored so that three 3×3×3 arrangements show one color each; counting faces, general n)

**Week 11. Inclusion–exclusion; permutations; probability** [Path 6; P&B 6.1.2, 6.2.4, 6.3; Engel 5]
- Inclusion–exclusion; derangements; surjections and Stirling numbers of the second kind
- Permutations: cycle decomposition, sign, inversions, fixed points; Stirling numbers of the first kind
- Burnside's lemma (counting under symmetry)
- Probability: equally likely cases, conditional probability, independence, relations among probabilities, geometric probability
- Expected value; linearity of expectation; indicator variables; expected-value recurrences; random walks and the gambler's ruin
- Law of total probability; Bayes' formula; complement rule
- Records (left-to-right maxima) of a random permutation and the harmonic number H_n
- Expected waiting time for a coin-flip pattern; best-of-n series by recursion; random walk with unit steps in random directions (expected squared distance)
- Pólya's enumeration theorem and the cycle index of the symmetric group; cycle structure of permutations that are squares
- Variance and its decomposition; conditional expectation and the law of total expectation; the union bound
- Markov chains: transition matrices, stationary distributions as eigenvectors, absorption probabilities; coupling (statement and use)

**Week 12. Recurrences; generating functions** [Path 5, 8; P&B 6.2.2, 3.1.2]
- Linear recurrences with constant coefficients (characteristic equation, repeated roots, inhomogeneous terms); Fibonacci identities
- Ordinary and exponential generating functions; roots-of-unity filter
- Catalan numbers by generating functions; Bell numbers
- Integer partitions: Ferrers diagrams, conjugation, Euler's odd-parts/distinct-parts theorem, generating functions for partitions
- Prouhet–Tarry–Escott problem and the Thue–Morse partition (equal power sums)
- Jacobi's triple product identity (statement and use); Euler's pentagonal number theorem
- The exponential formula for exponential generating functions; alternating (zigzag) permutations and Euler zigzag numbers
- ∏(1 + x^{2^n}) = 1/(1 − x) and binary expansions; the generalized binomial theorem; constant-term extraction by averaging over the unit circle; snake oil
- Uniqueness of base representations (balanced ternary, base −2 and −4); subset sums divisible by p by roots of unity (IMO 1995)
- Deferred exercises (from Week 2): ACPS 2.4.25 (number of triangulations of an n-gon; Catalan numbers)

## Unit 4: Algebra I

**Week 13. Identities and inequalities** [P&B 2.1; PFTB 1–2; Engel 7]
- Identities and substitutions; x² ≥ 0 and sums of squares (SOS)
- Cauchy–Schwarz (Engel form/Titu's lemma), Hölder, Minkowski, triangle inequality
- AM–GM (weighted), power means, Bernoulli, Young
- Rearrangement, Chebyshev's sum inequality, Schur, Muirhead, majorization and Karamata
- Jensen's inequality (convexity defined here); tangent line trick; smoothing; Abel summation
- Irrationality and linear independence of surds (1, √2, √3 over Q); denesting radicals; Lagrange's identity; the sum-of-cubes identity x³ + y³ + z³ − 3xyz
- Nesbitt, Maclaurin and Newton inequalities; Aczél, Popoviciu, Carlson and Huygens inequalities
- Equality cases of AM–GM and Cauchy–Schwarz; smoothing for convex functions (and strict smoothing)
- Substitutions for constraints: abc = 1 via x/y, y/z, z/x; xyz = x + y + z + 2 and xy + yz + zx + 2xyz = 1 (PFTB 1)
- Ravi substitution; homogenization and de-homogenization; QM–AM–GM–HM; weighted power mean; n − 1 equal value (n − 1 EV) principle
- SOS theorem and its criteria; Schur's inequality of every degree; reduction to endpoints by convexity or linearity in each variable; mushing

**Week 14. Polynomials I** [P&B 2.2.1–2.2.3; Engel 10]
- Division algorithm, remainder and factor theorems; roots and multiplicities; roots and the derivative
- Vieta's formulas; symmetric polynomials and Newton's identities
- Lagrange interpolation; finite differences and polynomials taking integer values
- Rational root theorem; integer polynomials (a − b | P(a) − P(b))
- Fundamental theorem of algebra; the logarithmic derivative p′/p = Σ 1/(x − x_i); multiplicity of a root in p′
- Iterates of integer polynomials: P(a) = b, P(b) = c, P(c) = a is impossible (USAMO 1974); cycles of integer-polynomial iterates have length at most 2
- Swapping the order of summation; partial fractions; Faulhaber's formula

**Week 15. Polynomials II; complex numbers and trigonometry** [P&B 2.2.4–2.2.6, 4.2; PFTB 11–12]
- Location of zeros (bounds, Descartes' rule of signs, Rolle); irreducibility (Gauss's lemma, Eisenstein's criterion, mod p reduction)
- Chebyshev polynomials
- Complex numbers: Euler's formula, de Moivre, roots of unity, cyclotomic polynomials
- Trigonometric identities, trigonometric substitutions, telescoping sums and products in trigonometry
- Gauss–Lucas theorem (roots of p′ lie in the convex hull of the roots of p); bounds on root moduli (Cauchy bound; increasing positive coefficients)
- Rouché's theorem; Perron's and Cohn's irreducibility criteria; |a₀| prime and larger than the other coefficients
- Integer polynomials with all roots on the unit circle are products of cyclotomic polynomials (Kronecker)
- Markov's inequality for polynomial derivatives (|p′| ≤ 4 on [−1, 1] for |p| ≤ 1, degree 2); Bernstein's inequality; extremal property of Chebyshev polynomials; T_n(½(x + 1/x)) = ½(xⁿ + x⁻ⁿ)
- Niven's theorem (rational multiples of π with rational sine or cosine); the Eneström–Kakeya theorem
- Extended Eisenstein criterion and Eisenstein over Z[i]; the argument principle; algebraic degree and minimal polynomials of roots

## Unit 5: Analysis I

**Week 16. Sequences and series** [P&B 3.1; Engel 9]
- Searching for a pattern; linear recursive sequences
- Limits: squeeze, monotone convergence, Bolzano–Weierstrass, Cauchy sequences, lim sup and lim inf, Stolz–Cesàro
- Series: comparison, ratio, root, integral and alternating tests; Abel and Dirichlet tests; rearrangements
- Telescoping sums and products
- Fixed-point method for recursive limits; contractions; uniqueness of the fixed point of cos x
- e = lim (1 + 1/n)ⁿ; Cesàro means; Cauchy's criterion; absolute convergence implies convergence; Leibniz test; d'Alembert's ratio test
- Engel and alternating Engel expansions of reals (greedy series of reciprocals)
- Deferred exercises (from Week 2): ACPS 2.4.22 (a_{n+1} = √(1 − a_n) converges to (√5 − 1)/2), ACPS 2.4.24 (lim 2^n a_n for the half-angle recursion)

## Unit 6: Geometry I

**Week 17. Angles** [EGMO 1; GR 1]
- Angle chasing, cyclic quadrilaterals, the inscribed angle theorem, tangents, directed angles mod 180°
- Similar triangles; the incenter/excenter lemma; Miquel's theorem; the Simson line
- Reim's theorem; antiparallel lines; the Iran incenter lemma; the shooting lemma
- Pitot's theorem; the butterfly theorem; Napoleon's theorem; Morley's theorem; Varignon's theorem; Pompeiu's theorem; the Steiner line
- O and H are isogonal conjugates; the diameter of the incircle lemma (BD = CX) and the Nagel line; Casey's theorem; the Sawayama–Thébault theorem

**Week 18. Power of a point; concurrence; centers** [EGMO 2–4; GR 1–2]
- Power of a point, radical axis and radical center
- Ceva and Menelaus (with trigonometric forms); triangle centers, Euler line, nine-point circle
- Law of sines and law of cosines; Stewart's theorem; areas (Heron, the sine formula)
- Feuerbach's theorem; Gergonne and Nagel points; Carnot's theorem; Brahmagupta's formula; the Steiner–Lehmus theorem
- Ratio lemma; prism lemma; perpendicularity criterion (EFFT); Apollonian circles; Fagnano's problem (the orthic triangle has least perimeter)
- Mass points and the center of mass (Prasolov 14)
- Bretschneider's formula; Euler's formula OI² = R(R − 2r)

**Week 19. Similarity transformations; coordinates and vectors** [EGMO 4, 10; GR 4; P&B 4.1.1–4.1.2, 4.1.6]
- Ptolemy's theorem and inequality; spiral similarity; homothety
- Vectors, dot and cross products, coordinates of lines and circles, the shoelace formula
- Isogonal conjugates and symmedians
- Monge's theorem (centers of homothety of three circles); the Fermat point (Steiner problem); Brocard points; the Lemoine (symmedian) point; the first isogonality lemma
- The A-Humpty and A-Dumpty points; mixtilinear incircles
- Geometric inequalities: Euler (R ≥ 2r), Weitzenböck, Hadwiger–Finsler, Erdős–Mordell, Ptolemy's inequality
- Geometric constructions with straightedge and compass; loci (Prasolov 7–8)
- Symmedian constructions (tangents at B and C meet on the A-symmedian); the transversal theorem

## Unit 7: Number theory II

**Week 20. Valuations; orders; primitive roots** [104 NT; NTSEP; H&W 6]
- p-adic valuations, the ultrametric inequality
- Orders modulo n; primitive roots and when they exist; the structure of (Z/pZ)*
- Primes dividing values of polynomials (Schur's theorem); prime divisors of cyclotomic values; infinitely many primes ≡ 1 mod n
- Hensel's lemma
- Prime divisors of Fermat numbers (≡ 1 mod 2^{n+1}); the order of 2 modulo p
- Lagrange's theorem: a polynomial of degree d has at most d roots modulo p; congruences of higher degree
- Prime divisors of n² + 1 (the n² + 1 lemma); gcd(a^m − 1, a^n − 1) = a^{gcd(m,n)} − 1

**Week 21. Quadratic residues** [104 NT; H&W 6; PFTB 19]
- Quadratic residues, Euler's criterion, Legendre and Jacobi symbols, quadratic reciprocity
- Primes ≡ 1 mod 4 (−1 is a residue); Fermat's theorem on sums of two squares; Thue's lemma; Gaussian integers
- Gauss's lemma for the Legendre symbol; Lagrange's four-square theorem; Legendre's three-square theorem (statement); Waring's problem (statement)
- Brahmagupta–Fibonacci identity (products of sums of two squares); Eisenstein integers and unique factorization in Z[ω]

**Week 22. Diophantine equations** [NTSEP 8; H&W 14; 104 NT; P&B 5.3.3–5.3.4]
- Pell's equation (fundamental solution, all solutions); continued fractions
- Vieta jumping
- General methods: modular obstructions, size and bounding, factoring, descent
- The Markov equation x² + y² + z² = 3xyz; Fermat's last theorem for n = 4 by descent; Catalan's conjecture (Mihăilescu, statement)
- Farey sequences and best rational approximations; Liouville's theorem and Liouville numbers
- Exponential Diophantine equations by modular arguments (e.g. 2^x + 8^y = 1 type)
- Conjugate numbers a ± b√d (Engel 14.4); Hurwitz's bound |α − p/q| < 1/(√5 q²) (statement); the transcendence of e
- Deferred exercises: Engel 8.6 (IMO 1988, by Vieta jumping)

**Week 23. Arithmetic functions** [NTSEP; H&W 16]
- Multiplicative functions, τ, σ, φ, Dirichlet convolution, Möbius inversion; perfect numbers
- The Euclid–Euler theorem on even perfect numbers; τ(n) is odd exactly for squares (the locker problem)
- Average order of d(n) and φ(n); the density of squarefree numbers is 6/π²; d(n) = O(n^ε)
- φ * 1 = id; Möbius inversion on posets (statement)

## Unit 8: Combinatorics II

**Week 24. Graph theory** [Diestel 1, 2, 4, 5; P&B 6.1.4]
- Paths, cycles, trees, bipartite graphs, Euler circuits, Hamiltonian cycles (Dirac's theorem)
- Euler's formula for planar graphs
- Matchings, Hall's theorem, König's theorem; graph coloring; tournaments (Rédei's theorem)
- Menger's theorem; Kuratowski's theorem (statement); Tutte's 1-factor theorem; Petersen's theorem; Ore's theorem
- Brooks' theorem; Vizing's theorem (statement); Cayley's formula and Prüfer codes
- Tournaments: Hamiltonian paths, score sequences (Landau's theorem), transitivity criterion by sums of squares of scores; the Petersen graph; the Moore bound
- The five color theorem; four color theorem (statement); max-flow min-cut (statement)
- Euler's formula on surfaces V − E + F = 2 − 2g (statement); the Gale–Ryser theorem on 0–1 matrices with given row and column sums
- Domino tilings and the Kasteleyn / Fisher–Temperley formula (statement)

**Week 25. Games and processes** [Engel 1, 13; 102]
- Invariants and monovariants in games and processes
- Winning and losing positions; Nim and the Sprague–Grundy theorem; strategy stealing; pairing and symmetry strategies
- Wythoff's game; Chomp and Hex (strategy stealing); common-knowledge puzzles; hat-guessing and weighing (information) problems
- Minimax recursion (dynamic programming over game states); mirror and pairing strategies

**Week 26. Extremal combinatorics** [Diestel 7, 9; P&B 6.1.5; PFTB]
- Turán's theorem; Ramsey's theorem and bounds; Schur's theorem; van der Waerden's theorem (statement)
- Sperner's theorem, the LYM inequality, Erdős–Ko–Rado
- The probabilistic method (basic form; alterations; Lovász local lemma)
- Markov's and Chebyshev's inequalities in probability; the second moment method
- Kővári–Sós–Turán (Zarankiewicz problem)
- Sauer–Shelah lemma; compression (shifting); Zykov symmetrization; max-cut (every graph has a bipartite subgraph with at least half the edges); Caro–Wei theorem
- Kings and median orders in tournaments; the Gallai–Hasse–Roy–Vitaver theorem; degenerate graphs and greedy coloring; embedding trees in graphs of large average degree
- Hypergraph Ramsey; the Erdős–Szekeres happy ending theorem (points in convex position); list coloring
- Block designs: Steiner systems, Kirkman's schoolgirl problem, finite projective and affine planes

**Week 27. Linear algebra method; constructions; combinatorial geometry** [PFTB 10, 13; 102; P&B 6.1.3]
- Rank arguments over R and F₂; the polynomial method
- Construction problems
- Combinatorial geometry: convex hull, general position, Helly's theorem, Pick's theorem, the Sylvester–Gallai theorem
- Oddtown and Eventown (all four parity variants); Fisher's inequality (uniform and nonuniform); the de Bruijn–Erdős theorem (n points, not collinear, determine at least n lines)
- Graham–Pollak theorem; Frankl–Wilson and Ray-Chaudhuri–Wilson theorems; Lindström's theorem; equal-sum and equal-union subfamilies
- Techniques: dimension counting, squaring a dependence, incidence and Gram matrices, positive definiteness, eigenvalues and walk counting, lights-out toggling over F₂
- Combinatorial Nullstellensatz; Chevalley–Warning; the Erdős–Ginzburg–Ziv theorem; covering a cube minus one vertex by hyperplanes (Alon–Füredi)
- Odd distances, equiangular lines, two-distance sets, packing complete bipartite graphs; tiling a rectangle by squares (Dehn: sides commensurable)
- Dissections (Bolyai–Gerwien theorem; Dehn invariant, statement); systems of points and segments; integer lattices; Minkowski's theorem on lattice points in convex bodies and its application to sums of two and four squares
- Carathéodory's and Radon's theorems; Sperner's lemma and Brouwer's fixed point theorem in the plane
- Unit distances (at most O(n^{3/2})) by Zarankiewicz counting; the Szemerédi–Trotter theorem and the crossing lemma (statements)
- Error-correcting codes: Hamming distance, perfect codes; Lindsey's lemma
- Deferred exercises: Engel 8.35 (n points, not all collinear, determine at least n lines)
- Deferred exercises (from Week 2): ACPS 2.3.33 (Pick's theorem by induction), ACPS 2.4.26 (Taiwan 1995, k lattice pairs), ACPS 2.4.28 (Pick's theorem by tiling)

## Unit 9: Linear and abstract algebra

**Week 28. Linear algebra** [P&B 2.3; EGMO App. A]
- Matrix operations, determinants (Vandermonde, circulant, block, tridiagonal), inverses, linear systems
- Vector spaces, bases, rank, trace; eigenvalues and eigenvectors; Cayley–Hamilton; Perron–Frobenius
- Spectral theorem (real symmetric and Hermitian); trace and determinant as sum and product of eigenvalues; integer matrices with integer inverses (det ±1)
- Skew-symmetric determinants and the Pfaffian; Gershgorin's theorem; the matrix determinant lemma (rank one plus diagonal); Cauchy and Hilbert determinants; Cramer's rule
- Idempotent and nilpotent matrices; functions of matrices by power series; the matrix-tree theorem; perfect matchings and determinants (Tutte matrix)
- Cauchy–Binet formula; det(I − AB) = det(I − BA) and AB, BA have the same characteristic polynomial; minimal polynomial; Sylvester's criterion for positive definiteness; Hadamard's determinant inequality and Hadamard matrices; orthogonal matrices, reflections and the Cayley transform; Hankel determinants (statement)
- Diagonally dominant matrices are invertible; tr(AB) = tr(BA) and AB − BA ≠ I; a one-sided inverse of a square matrix is two-sided; det(I_n + AB) = det(I_m + BA); perturbation by A − tI and density of invertible matrices; factor-theorem evaluation of determinants (vanishing when two variables are equal); det(I + tA²) ≥ 0 for real skew-symmetric A and conjugate pairs of eigenvalues

**Week 29. Groups, rings and fields; functional equations** [P&B 2.4, 3.4.1; Engel 11, 14.5]
- Binary operations; groups, subgroups, Lagrange's theorem, orders of elements; rings and fields; finite fields
- Functional equations: substitutions, injectivity and surjectivity, Cauchy's equation, fixed points
- Functional equations: quadratic (d'Alembert) equation, multiplicative and logarithmic Cauchy equations, pairing an equation with a transformed copy, orbits of iteration, the parallelogram law; Zorn's lemma and Hamel bases (non-linear solutions of Cauchy's equation)
- Groups: conditions forcing commutativity
- Characters of finite abelian groups and the discrete Fourier transform
- Cauchy's theorem for groups; Sylow's theorems (statement); the structure theorem for finite abelian groups; a finite subset of a group closed under the operation is a subgroup; Cayley graphs
- Fields: finite fields exist for every prime power, the multiplicative group is cyclic, irreducible polynomials over F_p exist; field extensions, degree and conjugates (statement level)
- Functional equations: Jensen's equation; involutions; shifting to f − f(0); g(x) = f(x)/x; logarithms to turn multiplicative into additive; constructions on prime factorizations; endgame for f(x)² = x² (pointwise trap)

## Unit 10: Analysis II

**Week 30. Limits, continuity and derivatives** [P&B 3.2.1–3.2.6]
- Limits of functions; continuity; uniform continuity; the intermediate value property; Darboux's theorem
- Derivatives; L'Hôpital's rule; Rolle, Lagrange and Cauchy mean value theorems
- Convex functions
- Extreme value theorem and compactness arguments; Brouwer's fixed point theorem (dimension 1 by IVT; statement in general); the Weierstrass approximation theorem (statement and use, e.g. vanishing moments)
- Leibniz's rule for the nth derivative of a product; Jordan's inequality (sin x ≥ 2x/π on [0, π/2])
- Continuous injective functions are strictly monotone; repeated Rolle's theorem with an exponential multiplier (e^{cx}f); convex duality (Legendre–Fenchel; supporting lines); Bernstein's theorem on totally monotone functions (statement)
- Lagrange multipliers done rigorously: compactness, boundary cases, ∇g ≠ 0

**Week 31. Integrals** [P&B 3.2.7–3.2.10, 4.1.5]
- Indefinite and definite integrals; integration tricks (symmetry substitution x → a + b − x, differentiation under the integral sign)
- Riemann sums; improper integrals; the Gamma and Beta functions; Wallis's product; Stirling's formula
- Inequalities for integrals; integrals in geometry (areas, volumes, arc length)
- Chebyshev's integral inequality; symmetrization with double integrals; error bounds for Riemann sums; Hilbert's and Steffensen's inequalities
- Euler substitutions; average distances; Archimedes' hat-box theorem; Crofton's formula
- Continuous probability with integrals: densities, uniform random points on an interval, square or sphere
- Simpson's rule and the trapezoid rule (exactness for cubics, error terms); Pappus's centroid theorem for solids of revolution
- Order statistics (the distribution of the maximum and the median of uniform samples); Sylvester's four-point problem; random points on a circle or sphere (semicircle and hemisphere arguments)

**Week 32. Series of functions; multivariable calculus; differential equations** [P&B 3.2.11, 3.3, 3.4.2–3.4.4]
- Taylor series with remainder; power series; Fourier series; irrationality of e and π
- Partial derivatives, Lagrange multipliers; multiple integrals, change of variables, Fubini; Green's, Stokes' and the divergence theorems
- First- and higher-order ODEs; problems solved with ODE techniques
- Parseval's identity; Weyl's equidistribution criterion; van der Corput's difference theorem
- Sturm's comparison principle; the Euler–Cauchy equation; the Laplace transform; Gronwall-type uniqueness for integral equations
- Fubini–Tonelli; the Hessian and the second derivative test; the Gauss–Bonnet theorem (P&B 3.3.3); irrationality of at least one of e + π and eπ
- Eulerian mathematics (ACPS 9.4): the product formula for sin x and ζ(2) = π²/6
- The Gaussian integral; Euler's theorem on homogeneous functions; the implicit function theorem (statement); existence and uniqueness for ODEs (statement)
- The Riemann zeta function and Dirichlet series (convergence, ζ(2), the alternating zeta function); Cauchy's surface-area formula (average projection)

## Unit 11: Geometry II

**Week 33. Inversion** [EGMO 8; GR 5]
- Definition and properties of inversion (lines and circles, angles, distances under inversion); inverting around a well-chosen point; orthogonal circles; √(bc) inversion
- Ptolemy's inequality by inversion; Pappus chain; Steiner's porism (statement)
- Coaxal circles; Feuerbach's theorem by inversion; mixtilinear incircles by inversion

**Week 34. Complex numbers and barycentric coordinates** [EGMO 6–7]
- Complex numbers: unit-circle setup, collinearity and concyclicity criteria, foot of a perpendicular, intersection of chords, incenter parametrization with a², b², c²; rotations and spiral similarities as multiplications
- Barycentric coordinates: setup, area formula, displacement vectors, distance formula, perpendicularity, circles, Conway's notation; the standard centers in coordinates

**Week 35. Projective geometry; conics; three dimensions** [EGMO 9; GR 6; P&B 4.1.3–4.1.4; Prasolov]
- Cross-ratio, harmonic conjugates, poles and polars; Desargues, Pappus, Pascal, Brianchon
- Conics and other plane curves; coordinate geometry in three and more dimensions
- Brocard's theorem (polar of the diagonal intersection); the Newton–Gauss line and the Gauss–Bodenmiller theorem
- Chasles; affine and projective transformations; spherical triangles (Girard's area formula)
- The Cayley–Menger determinant (volume of a tetrahedron from edge lengths)
- The cyclic quadrilateral configuration: the diagonal triangle is self-polar, O is its orthocenter, the Miquel point is the inverse of the diagonal intersection; the Euler point of a cyclic quadrilateral
- Projective transformations that fix a circle; affine transformations to an equilateral triangle; the principle of duality

## Section map of the course books

Every chapter and section of every course book is assigned to a week, or marked out of scope with the reason. Exercises in a section go to that section's week unless they need a later topic (exercise rule above).

| Book | Section | Week |
|---|---|---|
| P&B | 1.1–1.2 / 1.2 strong induction / 1.3 / 1.4 / 1.5 | 1 / 2 / 3 / 4 / 5 |
| P&B | 2.1 / 2.2.1–2.2.3 / 2.2.4–2.2.6 / 2.3 / 2.4 | 13 / 14 / 15 / 28 / 29 |
| P&B | 3.1 / 3.2.1–3.2.6 / 3.2.7–3.2.10 / 3.2.11 / 3.3 / 3.4.1 / 3.4.2–3.4.4 | 16 / 30 / 31 / 32 / 32 / 29 / 32 |
| P&B | 4.1.1–4.1.2, 4.1.6 / 4.1.3–4.1.4 / 4.1.5 / 4.2 | 19 / 35 / 31 / 15 |
| P&B | 5.1.1 / 5.1.2 / 5.1.3 / 5.2.1–5.2.2 / 5.2.3–5.2.6 / 5.2.7, 5.3.1–5.3.2 / 5.3.3–5.3.4 | 9 / 4 / 8 / 6 / 7 / 8 / 22 |
| P&B | 6.1.1 / 6.1.2 / 6.1.3 / 6.1.4 / 6.1.5 / 6.2.1, 6.2.3 / 6.2.2 / 6.2.4, 6.3 | 10 / 11 / 27 / 24 / 26 / 10 / 12 / 11 |
| ACPS | 1, 2.1–2.3 / 2.4 / 3.1 / 3.2 / 3.3 / 3.4 | 1 / 2 / 5 / 4 / 3 / 5 |
| ACPS | 4.1 / 4.2 / 4.3 / 4.4 | 24 / 15 / 12 / 25 |
| ACPS | 5.1 / 5.2, 5.5 / 5.3 / 5.4 | 10 / 13 / 16 / 14 |
| ACPS | 6.1–6.2 / 6.3 / 6.4 | 10 / 11 / 12 |
| ACPS | 7.1 / 7.2 / 7.3 / 7.4 / 7.5 | 6 / 7 / 23 / 22 / 21 (sums of two squares), 7 (combinatorial Fermat), 1 (prime-valued polynomials) |
| ACPS | 8.1–8.3 / 8.4 / 8.5 (inversion: 33) | 17 / 18 / 19 |
| ACPS | 9.1–9.3 / 9.4 | 30–31 / 32 |
| Engel | 1–2 / 3 / 4 / 5 / 6 / 7 / 8 / 9 / 10 / 11 / 13 | 5 / 4 / 3 / 10–12 / 6–9 / 13 / 1–2 / 16 / 14–15 / 29 / 25 |
| Engel | 12.1–12.2 / 12.3 | 19 / 17–18 |
| Engel | 14.1 / 14.2 / 14.3 / 14.4 / 14.5 / 14.6 | 24 / 4 / 2 / 22 / 29 / 8 |
| PFTB | 1, 2, 3, 6 / 4 / 5 / 7 / 8, 9 / 10, 13 / 11 / 12 / 14 / 15 / 16 / 17 / 18, 20 / 19 | 13 / 9 / 21 / 26 / 12 / 27 / 20 / 14 / 27 / 4 / 3 and 32 / 6 / 31 / 21 |
| 104 NT | ch. 1: divisibility to Bézout, numerical systems / modular arithmetic to Euler / linear Diophantine, floor, Legendre / multiplicative functions, divisors, perfect / Fermat and Mersenne numbers; problems | 6 / 7 / 8 / 23 / 6; by topic |
| NTSEP | 1.1–1.5, 1.7 / 1.6 / 2 / 3 / 4 / 5 / 6.1–6.4 / 6.5 / 7.1–7.2, 7.4 / 7.3 / 8.1, 8.2.1 / 8.2.2–8.3 / 9.1 / 9.2 / 9.3 / 10 / 11 | 6 / 8 / 8 / 8 / 6 / 1–5 / 23 / 8 / 7 / 20 / 8 / 22 / 21 / 6 / 12 and 16 / 9 / by topic |
| Path | 1–2 / 3–4 / 5 / 6 / 7 / 8 / 9 | 10 / 10 / 12 / 11 / 10 / 12 / by topic |
| 102 | all problems | by topic (weeks 10–12, 24–27) |
| EGMO | 1 / 2 / 3 / 4 / 5 / 6 / 7 / 8 / 9 / 10 / 11 / App. A | 17 / 18 / 18 / 19 / 18–19 / 34 / 34 / 33 / 35 / 19 and 35 / 35 / 28 |
| GR | 1 / 2 / 3.1–3.3 / 3.4–3.9 / 4 / 5 / 6 | 17–18 / 18 / 18 / 35 / 19 / 33 / 35 |
| Prasolov | 1–6 / 7–8 / 9–11 / 12 / 13–19 / 20 / 21 / 22, 24–26 / 23 / 27 / 28 / 29–30 | 17–18 / 19 / 19 / 18 / 19 / 4 / 3 / 27 / 5 / 1–2 / 33 / 35 |
| H&W | 1–2, 22 / 3, 10–11 / 4 / 5, 6.1–6.4, 6.6, 6.9 / 6.5, 6.7, 6.10–6.13, 12, 20 / 6.8, 7, 8.3 / 9 / 13 / 16, 18 / 19 / 21 / 23 / 24 | 6 / 22 / 6 and 13 / 7 / 21 / 20 / 6 (Nim: 25) / 22 / 23 / 12 / 12 and 21 / 3 and 32 / 27 |
| H&W | out of scope: 5.8 (regular 17-gon), 6.14–6.15, 8.5–8.9 (Bauer, Leudesdorf), 9.10–9.13 (measure zero, normal numbers), 14–15 (quadratic fields, ideals), 17 (Dirichlet series beyond ζ), 19.12–19.15 (Rogers–Ramanujan), 20.6–20.13 (quaternions), 22.10–22.20 (analytic prime theory) | research-level; statements only where a week above names them |
| Diestel | 1.1–1.6, 1.8 / 1.9 / 2.1–2.2 / 2.5 / 3.1, 3.3 / 4.1–4.2, 4.4 / 5.1–5.3 / 6.2 / 7.1 / 8.1 / 9.1–9.2 / 10.1 / 11.1–11.3 | 24 / 27 / 24 / 4 / 24 / 24 / 24 / 24 (statement) / 26 / 3 / 26 / 24 / 26 |
| Diestel | out of scope: 1.7, 2.3–2.4, 3.2, 3.4–3.5, 4.3, 4.5–4.6, 5.4–5.5, 6.1, 6.3–6.6, 7.2–7.5, 8.2–8.8, 9.3–9.4, 10.2–10.3, 11.4, 12 | graph minors, flows, infinite graphs, regularity: not used in olympiad or Putnam problems |

## Sources swept

Completed on 2 Dec 2026, and merged above:
- **Course books.** Every chapter and section of all thirteen books is assigned in the section map; named theorems, lemmas, inequalities, identities, formulas, criteria, principles and problems were extracted from the full text of each book and the competition-relevant ones kept.
- **E. Chen:** *Unofficial syllabus for math olympiads*, *Lemmas in AoPS geometry*, *Olympiad inequalities*, *Introduction to functional equations*, *Monsters*, *Orders modulo a prime*, *The Chinese remainder theorem*, *Expected uses of probability*, *Summation*, *SOS*, *Lagrange multipliers done correctly*, *How to use directed angles*, *The incenter/excenter lemma*, *Mixtilinear incircles*.
- **P.-S. Loh:** CMU Putnam seminar 2016, all 14 lectures; MOP handouts on combinatorics of sets, extremal combinatorics, convexity, advanced methods in combinatorics, graph theory and designs, combinatorial gems, extremal graph theory, algebraic methods in combinatorics, collinearity and concurrence, number theory, sequences, functional equations.
- **Y. Zhao:** all 21 olympiad handouts on yufeizhao.com/olympiad: integer polynomials, inequalities, polynomials, determinants, linear algebra tricks for the Putnam, bijections, algebraic techniques in combinatorics, tiling, counting in two ways, the three combinatorics lecture sets, lemmas in Euclidean geometry, cyclic quadrilaterals, three lemmas in geometry, power of a point, circles (and its prelude), similarity, a^n ± 1, modular arithmetic.
- **J. Matoušek:** *Thirty-three miniatures*; **L. M. Lovász:** *Oddtown, Eventown, and Fisher's inequality*.
- **The Putnam itself:** the official-style solutions in Kedlaya's Putnam archive for every year 2000–2025 (312 problems), read for every theorem, lemma, identity and technique they use.


Research-level material in the reference books (graph minors, Hadwiger's conjecture, analytic number theory beyond statements) is not listed; it does not appear in olympiad or Putnam problems.

Each week's run repeats the sweep for its own topic: the cited book sections (step 1 of the workflow in `CLAUDE.md`) and the standard handouts on that topic (E. Chen, Y. Zhao, P.-S. Loh, MIT 18.A34 problem sets, AoPS lecture threads), and adds what is missing here.

