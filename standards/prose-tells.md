# Prose tells: what makes a handout read as machine-written

Aaron, 2026-12-11: the handouts still read as AI-written ("full of AI slop"). Every handout, solutions file, review packet, exercise page and audit sentence that a reader sees follows this file, together with [the writing guide](writing-guide.md) and [the reference style dossier](reference-style.md). The dossier records how Composing Programs (CS 61A), the Stat 20 notes (Stat 20), 3Blue1Brown and BetterExplained (Math 54, Math 110) actually write, measured from their full pages; its Section 7 rules govern headings, openings, questions, code, terms, voice rates and solutions. Where this file and a course's reference disagree, Section 7.9 of the dossier decides.

The rules come from two MIT-licensed skills, kept in full in `standards/prose/`:

- **humanizer** (Siqi Chen, `blader/humanizer`, v4.0.0): `prose/humanizer.md`, patterns §1–§26.
- **declauding** (Oskar Austegard, `oaustegard/claude-skills`, v0.19.0): `prose/declauding-register.md` (entries 1–60), `prose/declauding-exceptions.md` (when a flagged shape carries a claim and stays), `prose/declauding-opus-5.md` (where this model's tics sit: headers and paragraph closers), and the linter `scripts/prose/declaude_lint.py`.

Read the two skills when a passage is in doubt. This file is the short version, written for handouts, with examples from them.

## Voice rates

Each course's prose stays inside the rates of its reference (dossier 7.7): for CS 61A, "we" 8–25 and "you" 0–4 per 1000 words, at most one question per section, mean sentence 16–20 words, no "I", almost no contractions; Stat 20 adds "you" 3–12 and 2.5–5 questions per 1000; Math 54/110, "you" 10–25 and 3–8 questions per 1000. `scripts/check_prose.py` prints the rates.

**No locked formats, in any course (Aaron, 2026-12-11: "i dont want ANYTHING to be constrained to a specific, or even a finite number of locked formats"). Write each Motivation box, section opening, example and solution in the form its own content needs. The rules here and in the reference dossier describe what good writing does and what to avoid; they are not templates or a menu of shapes to rotate through.**

## The test

For every sentence: is it saying the thing, or performing having had the thought? A sentence that builds suspense, announces that a point is coming, or sums up what the reader just saw is performing. Rewrite it so that it states the fact, or delete it.

The second test, from humanizer: every sentence must add something the reader did not already have.

## Staging (strongest tells; one sighting is enough)

1. **Not X but Y.** "It's not X, it's Y", "not just X, but Y", "X rather than Y", "This does not mean X. It means Y.", a clipped tail ", not Y." Keep a contrast only when the reader actually holds X (a misconception the section names and corrects with a case), and then say what X gets wrong.
   - Bad: "Where the function is *called* plays no part in this."
   - Good: "The parent is the frame where `def` ran, even when the function is called from another frame."
2. **Withheld answer, suspense, drum roll.** "Two lines appear, and one of them comes from inside the call." "Only then does…" "Here's the catch." "That answers the extra 1." A Motivation box poses a real problem in plain words; it does not tease.
3. **Announce, then deliver.** "Two forms skip work." "The rule in general:" "There are two places to get tests from:" State the content; a list can follow a plain lead-in that names what is listed ("`and`, `or` and conditional expressions can skip evaluating an operand."). A code lead-in says what the code does ("The version below yields the partitions one at a time."); "below" and "the following" are fine in such a sentence (dossier 7.9.2).
4. **Closers and epigrams.** A paragraph's last sentence that restates the paragraph as a maxim ("Every redraw counts the list that is actually stored.", "That is Python's parent-frame rule, written as code."). Delete it unless it states a new fact.
5. **Significance designations.** "the real question", "the key step", "the part that matters", "what really matters", "essential", "crucial". Say the step.
6. **Verdict headers.** A heading is a topic noun phrase naming what the section holds, in the reference's own words ("Memoization", "Lexical scope", "Generators and yield statements"; dossier R-H1, R-H2, and R-H5 for the CS 61A final review), not its conclusion ("Pattern names bind; guards compare", "Generators run only when pulled") or a description of a sub-point ("What the cache key must contain"). Also allowed: "Example: <named instance>", a gerund for an activity ("Measuring efficiency"), a misconception the section corrects ("What a p-value is not"), and in Math 54/110 a question the section answers (one heading in four at most). Sentence case, no colon-and-clause.
7. **Arguing with no one.** "You might expect…", "It's tempting to…", "One might think…" are allowed only when the wrong expectation is the actual mistake students make and the text shows the case where it fails (writing guide §1.5). Never as a run-up.

## Rhythm by rule

8. **Forced triads.** Three parallel items, three sentences opening the same way, "X, Y, and Z" cadences. Keep three only when there are three things.
9. **Dashes.** No em dashes (`---`) and no spaced en dashes in prose. Use a period, comma, colon or parentheses. Ranges (`1--5`), titles of published exams, and code keep theirs.
10. **Fragment runs and one-line beats.** "Count on the actual input." A short sentence is fine when it carries a fact; a row of them is cadence.
11. **Participle tails.** "…, making the code easier to test." Make it its own sentence or cut it.

## Inflation and vocabulary

12. **Stock AI words.** additionally, align, bolster, crucial, delve, enhance, essential (as emphasis), foster, garner, highlight (verb), interplay, intricate, key (adjective), landscape, leverage, meticulous, pivotal, robust (figurative), seamless, showcase, testament, underscore, valuable, vibrant; quietly, plainly, simply, clearly, notably, importantly.
13. **Copula avoidance.** "serves as", "acts as", "stands as", "represents", "boasts", "features" for *is* and *has*.
14. **Abstraction agency.** "the cache stops the hits", "the figure shows", "the rule lets", "the key holds". A person or a program does things; an abstraction does not. "The call returns", "Python looks up", "you write".
14a. **No metaphors or metonyms (Aaron, 2026-12-11: "NO METONYMS").** Say the literal thing. Not "recording by hand where it left off" but "storing the current index in an attribute"; not "the evaluator is where the rules live" but "the evaluator implements the rules"; not "every name sees the change" but "every name refers to the changed list"; not "the call reaches Account" but "the call runs Account.withdraw"; not "walks the list" but "goes through the list one element at a time". Standard technical terms that began as figures (tree, branch, leaf, shadow, frame, lazy) are literal names and stay. `check_handout.py` flags the common ones; read for the rest.

15. **Flat certainty.** "never", "nothing", "always", "exactly" used for emphasis instead of as checked claims. Keep them when they are the mathematical or semantic fact ("`WHERE` cannot contain an aggregate").

## Formatting by rule

16. **Bold labels.** Lists and steps whose items each open with `\textbf{Label:}` ("**Mutation** changes a box", "**Blank (a) — overshoot base case:**"). Remove the label when the sentence already says what it is; keep a label only when the reader scans for it (a part letter (a), (b); a term being defined).
17. **Decorated headings and `\textbf` scattered in prose** for emphasis.

## Compressed syntax (what a cleanup pass tends to produce)

18. **Noun stacks** ("memo hit/miss count table"), **dropped "that"**, **verbed nouns**, an **arrow for a verb** ("`f(3)` → miss"), and **coined terms never introduced** ("the gate program", "the shared box"). Write the full sentence; a longer sentence that parses on the first read is better than a short one that does not.

## Leftovers

19. **Chatbot residue and self-description.** "Here is…", "Here's the code", "Below:", "In this section", "Let's dive in / explore / take a look / break this down". Show the code and say what it does. "Let's" is allowed only as the references use it (dossier 7.9.1): in Stat 20 and Math to start a computation or simulation the reader does with us ("Let's compute det(A − λI) for this matrix."), and in CS 61A only as "Let's return to <earlier example>".
20. **Process narration in reader-facing text.** How the file was made, what was checked, what an earlier version said: these go in `audit.md`.

## Do not overcorrect

- Keep every claim, number, condition and caveat. Run `declaude_diff`-style checks by reading claim by claim.
- Keep certainty where it is earned, keep "you" and "we" (writing guide §2), keep a genuine aside.
- Do not make every sentence the same length, and do not compress (item 18).
- Do not invent a fact to make a sentence concrete.

## Solutions files

A solution gives the answer and the reasoning that gets there, in whatever order and form makes that reasoning easiest to follow for that problem: a short paragraph, steps, a trace, a table of values, code with a sentence about it. There is no fixed template.

- State the answer plainly somewhere the reader finds it at once, and include a check where an edge case could go wrong.
- No bold-label steps ("**Tracing super():**"), no em dashes, no "Ownership & why not 5:" run-in labels. A step that needs a name gets it as the first words of an ordinary sentence ("At a leaf, …").
- Every intermediate value the reader would compute appears (frames, cache contents, rows), in the order it happens.
- No "Idea." label. When the choice of method needs a reason, give it in an ordinary sentence where it helps; `\idea{...}` now prints as a plain paragraph and is not required.

## How to check

1. `python -B scripts/check_prose.py <packet>` flattens each `.tex` file to its prose and runs the declauding linter. Each hit is a candidate: rewrite the sentence, or record in `audit.md` why it stays (with the exceptions file's reason).
2. `python -B scripts/check_handout.py` hard-fails the high-precision tells (em dashes in prose, the stock words above, "not X but Y" forms, "Here is/Below,", bold-label list items in solutions).
3. A reader that did not write the text (a subagent or a separate session) reads every heading, every paragraph's first and last sentence, and every Motivation box against items 1–7, and lists what still reads as staged. Fix each point or say why it stands. The drafting model reviewing its own prose is not independent (declauding, step 2b).
