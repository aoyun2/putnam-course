# Ideas, and where they were introduced

Read this list before writing a week. When a problem uses an idea on the list, say so in the text and link to its first use (`\xlink{week01}{target}{...}`). Add the new ideas of the week.

| What the problem says | Idea | First use |
|---|---|---|
| not a square; find all n for which ... is a square | bounding between consecutive squares; remainder modulo 4 | week01 `ex-hungary`, `fact-squeeze`, `ex-bsquare` |
| an integer lies in an interval; infinitely many cases | bounding, so that only finitely many cases are left | week01 `ex-hungary` |
| prove a statement whose last line is known | penultimate step | week01 `ex-hungary` |
| even or odd; open or closed; a sum or product of many things | pairing, and the objects that are their own partners | week01 `ex-lockers` |
| a process described round by round | change the point of view: follow one object | week01 `ex-lockers` |
| gcd, a common divisor | combine to eliminate the variable; consecutive numbers have no common factor | week01 `ex-aime`, `thm-euclid` |
| find the largest value | a bound for all cases and one case that reaches it | week01 `ex-aime` |
| a large number in the statement | small number or a letter | week01 `ex-lockers`, `ex-aime` |
| infinitely many | suppose finitely many and use the list | week01 `thm-euclid`, `ex-threemod4` |
| no solution, irrational | the negation gives a solution to calculate with; choose the smallest one | week01 `ex-sqrt2` |
| two squares in an equation | difference of squares, a product | week01 `ex-bsquare` |
| an integer expression is never 0 | a modulus for which the remainder is never 0 | week01 `ex-parity` |
| polynomial with integer coefficients | a − b divides P(a) − P(b) | week01 `ex-euler`, `fact-poly` |
| has a real root | two points with different signs | week01 `ex-greece` |
| an unusual number in the hypothesis (r + 1, n² + 1) | find the example with one less; it shows the proof | week01 `ex-tomescu`, `ex-mantel` |
| for every n | find the old case inside the new one | week01 `thm-fermat` |
| exactly one, in a finite set | show that nothing occurs twice | week01 `ex-inverse` |
| the inductive step fails by a little | strengthen the statement with an unknown constant | week01 `ex-wallis` |
| fixed numbers, nested expression | replace the numbers by letters; prove all cases together | week01 `ex-radical` |
| a recursion or equation that reaches back two or more terms | strong induction with as many base cases as the step reaches back | week02 `ex-russia`, `thm-strong` |
| a polygon, a tree, a set | cut into smaller pieces of the same kind of unknown sizes; assume all smaller cases | week02 `ex-diagonal`, `fact-tree` |
| two pieces that carry colorings or labels | rename the colors in one piece so that they agree where the pieces meet | week02 `ex-threecolor` |
| a strictly increasing integer-valued function | one known value f(N) = N fixes all values below N | week02 `ex-putnam63` |
| an inequality between a mean of n numbers and the same expression at the mean | forward–backward induction: 2, then 2m, then n from n + 1 by adding the mean | week02 `thm-amgm`, `ex-busneag` |
| an identity for Fibonacci numbers | the addition formula from tilings; Cassini; M^n; telescoping | week02 `fact-fibadd`, `fact-cassini` |
| a linear recursion u_{n+1} = p u_n + q u_{n−1} | try u_n = x^n; the roots of x² = px + q | week02 `fact-binet` |
| gcd of two terms of a sequence | the Euclidean algorithm on the indices, by induction on the sum | week02 `thm-fibgcd` |
| every positive integer is a sum of ... | greedy: take the largest term; the remainder is too small to need it again | week02 `ex-zeckendorf` |
| a process that halves (every second person, binary digits) | a recursion from n to n/2 | week02 `ex-josephus` |
| conditions that some expressions are integers | draw the point with those coordinates; count lattice points | week02 `ex-lattice` |
| two processes at different times | draw both against time in one picture | week02 `ex-monk` |
| motion relative to something that moves | the frame in which it stands still | week02 `ex-hat` |
| can this state be reached; a reversible rule | work backwards; finitely many states and a reversible rule give a period | week02 `ex-circle`, `ex-1993` |
