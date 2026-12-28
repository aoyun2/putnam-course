# Topic notes

For each week: the idea, what is difficult about it, and the kind of teaching that follows. These are working notes for whoever writes the handout. Nothing in them may be copied into a handout, and a handout never says what people get wrong. Write or correct the entry before writing the week, and correct it again when writing shows it was wrong. See [the writing core](writing-core.md).

## Unit 1: Methods of proof and strategies

- **Week 1, contradiction and induction.** Contradiction gives something to calculate with: from "there is no such number" we get a number, from "infinitely many" a finite list. It is worth using exactly when the negation contains more than the statement. Induction replaces a statement for all $n$ by one step; in competition problems the step is hidden, so the week is about ways to find it. *Teach by* starting from the problem and computing until the reason is visible (the products are one less than a square), and by letting the picture carry the reason where there is one: $4\cdot6$ dots moved into a $5\times5$ square, two squares of side $b$ in a square of side $a$, a row that is hit at 30 and therefore not at 31, multiplication by 3 as a rearrangement of $1,\dots,6$. For strengthening, plot $1/Q_n^2-3n$, from which the stronger bound can be read off.
- **Week 2, strong induction, recursion.** The step may use any smaller case, so the question is which smaller case the problem breaks into. The object tells: a polygon cut by a diagonal gives two polygons of unknown sizes; a number $n$ halves (Josephus, $2^r(2m+1)$); a recursion of order two needs two earlier terms and two base cases. What is hard is that nothing says in advance how far back the step reaches, and the base cases have to cover every case the step cannot reach (postage $3a+5b$ from $n-3$ needs three). Cauchy's induction goes up in large steps and comes back down, which is only useful when doubling is easier than adding one; the backward step works by adding a value that changes nothing (the mean itself). A recursively defined sequence is the object, and its identities come from one structural fact: for Fibonacci, the tilings of a strip cut at a point give $F_{m+n}=F_{m+1}F_n+F_mF_{n-1}$, and most of Engel's fifteen identities are special cases or telescoping sums. *Teach by* a step that visibly needs $u-1$ as well as $u$ (Russia 1995), a polygon split into two pieces, AM–GM proved for 2, then 4, then 3 from 4, the tilings of a strip and the squares in a Fibonacci rectangle, Josephus computed for $n\le16$ and then explained by halving. Recasting (ACPS 2.4): the same problem read as a picture (lattice points in a parallelogram), as a coloring (gallery guards from the 3-coloring), as a statement about directions (planets), or from another frame (the hat); working backwards when each state has few predecessors.
- **Week 3, pigeonhole.** The principle is trivial; choosing the boxes is the problem. The number of objects in the statement usually tells how many boxes there must be. *Teach by* reading the number first ("$n+1$ numbers from $1,\dots,2n$", so $n$ boxes) and then looking for boxes in which two objects do what is wanted. Erdős–Szekeres: the boxes are pairs of lengths.
- **Week 4, extremal principle, descent.** The largest or smallest object has a property for free: every change makes it worse. Descent is the same with "smaller solution" as the change. What is hard is which quantity to make extreme, and that an extreme one exists. *Teach by* trying the wrong quantity first where it fails for a visible reason, and by checking existence every time (finite sets, positive integers, not positive reals).
- **Week 5, invariants, coloring.** To show that something cannot be reached, find a quantity that the moves do not change. To show that a process ends, find one that only goes one way. *Teach by* carrying out the moves on a small case, writing down several quantities after each move, and seeing which stay the same. A coloring is an invariant drawn on the board: weight the squares so that every tile has the same weight.

## Unit 2: Number theory I

- **Week 6, divisibility, gcd.** The gcd is the smallest positive number of the form $ax+by$, and nearly everything (Euclid's lemma, unique factorization) follows from this. *Teach by* running the Euclidean algorithm backwards on numbers.
- **Week 7, modular arithmetic.** A congruence is an equation in which we agree to ignore multiples of $m$. Multiplication by a unit rearranges the residues; Fermat, Euler and Wilson are three products over such a rearrangement or pairing. *Teach by* the multiplication table modulo 7 against modulo 6.
- **Week 8, CRT, Diophantine equations, floor.** CRT: a remainder modulo $mn$ is a pair of remainders. For equations, a factorization or a modulus reduces infinitely many cases to finitely many, and the work is in choosing which. Legendre's formula counts multiples instead of factorizing.
- **Week 9, LTE and binomial congruences.** How many times does $p$ divide $a^n-b^n$? Raising to the $p$-th power adds exactly one. *Teach by* a table of exponents for $3\mid 2^n+1$, from which the lemma is read off, and by the case $p=2$, where the table looks different.

## Unit 3: Combinatorics I

- **Week 10, bijections, double counting.** Count something easier that has the same size, or count one thing twice. A binomial identity should be proved by saying what both sides count. Reflection: the bad paths are in bijection with all paths to another endpoint. *Teach by* drawing the paths and reflecting one.
- **Week 11, inclusion–exclusion, probability, Burnside.** Inclusion–exclusion corrects for what has been counted too often. Linearity of expectation needs no independence, and this is why it solves problems that counting cannot. Burnside: average the number of fixed colorings.
- **Week 12, recurrences, generating functions.** A sequence becomes one function, and a recurrence becomes an equation for it. Multiplying two series is choosing one item from each. *Teach by* the coins problem, where the product is visible.

## Unit 4: Algebra I

- **Week 13, inequalities.** Find the equality case first. It says which inequality can be used, because every step must be an equality there. *Teach by* a plausible proof that is not sharp and therefore cannot work.
- **Week 14, polynomials.** A polynomial is given by coefficients, by roots or by values, and problems are solved by changing from one description to another.
- **Week 15, roots, complex numbers.** Roots of unity turn a question about remainders into a sum. For irreducibility, look modulo a prime, where there are few candidates.

## Unit 5: Analysis I

- **Week 16, sequences and series.** Compute terms, guess the size, then prove a bound of that size. Telescoping is looking for a difference; Stolz–Cesàro is L'Hôpital's rule for sequences.

## Unit 6: Geometry I

- **Week 17, angles and circles.** Four points on a circle are recognized by angles and then give new angles; the solution alternates between the two. Directed angles remove the case distinctions.
- **Week 18, power of a point, Ceva, Menelaus.** The power of a point is one number that every line through the point gives, so it compares lengths on different lines. Three radical axes meet because equality is transitive.
- **Week 19, similarity transformations.** Look for the map (homothety, spiral similarity) that takes one part of the figure to another; incidences are then images of incidences.

## Unit 7: Number theory II

- **Week 20, orders, primitive roots.** The order of $a$ divides every exponent with $a^n\equiv1$. Hensel: a root modulo $p$ can be corrected digit by digit.
- **Week 21, quadratic residues.** Half of the nonzero residues are squares, and Euler's criterion decides by one power. Sums of two squares: divisibility in $\mathbb Z[i]$.
- **Week 22, Pell, Vieta jumping.** Pell: solutions multiply. Vieta jumping: a quadratic with one integer root has another, and the smaller one contradicts minimality.
- **Week 23, multiplicative functions.** Know the values at prime powers. Möbius inversion undoes a sum over divisors.

## Unit 8: Combinatorics II

- **Week 24, graphs.** Longest paths, leaves, degree sums. Hall's condition is obviously necessary; the proof shows where it is used up.
- **Week 25, games.** A position is lost if every move leads to a won one. Nim: the xor is an invariant that the winner restores.
- **Week 26, extremal and probabilistic combinatorics.** If a random object has the property with positive probability, there is one.
- **Week 27, linear algebra method.** Turn objects into vectors; independence bounds their number.

## Unit 9: Linear and abstract algebra

- **Week 28, matrices.** Rank, trace and eigenvalues are what does not depend on the basis.
- **Week 29, groups, functional equations.** Cosets have equal size. For functional equations, substitute values that make terms cancel, and look for injectivity.

## Unit 10: Analysis II

- **Week 30, continuity, mean value theorem.** Choose an auxiliary function so that the theorem says what the problem asks.
- **Week 31, integrals.** Symmetry of the interval, substitution, and comparison with sums.
- **Week 32, series, multivariable calculus.** A Taylor polynomial with a remainder turns a limit into algebra.

## Unit 11: Geometry II

- **Week 33, inversion.** Circles through the center become lines, so choose the center where many circles meet.
- **Week 34, complex numbers, barycentrics.** Computation replaces the figure when the points have simple coordinates; the skill is in choosing the unit circle or the reference triangle.
- **Week 35, projective geometry.** Cross-ratios survive projection. A harmonic bundle can be moved from one line to another through a point.
