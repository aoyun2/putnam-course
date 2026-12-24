# Writing core

Follows the writing core of `aoyun2/berkeley`, adapted to a problem-solving course.

## Start from the topic, not from this document

Every topic has its own central idea, its own difficulties, and its own reason for existing. The way to teach it comes from those, and it is different each time. There is no standard opening, no standard order of sections, no number of examples or exercises that a handout must have, and no box that must appear (Aaron, 2026-12-22: "Every single topic needs a unique methodology for teaching it because the core ideas, the foundational ideas, are unique").

Before writing, answer these for the topic in question, from the mathematics or the code itself:

- What does someone who understands this see that someone who only knows the procedure does not see?
- What would a good student believe just before learning it, and where exactly is that belief wrong or incomplete?
- What is the smallest case in which the idea is already completely present?
- Which later facts become obvious once the idea is understood? Those need little space. Which stay hard anyway? Those need the space.
- What activity makes the idea clear: a computation, a picture, a prediction of what code prints, an attempt at a proof that fails, two examples side by side, a change of one number?

[Topic notes](topic-notes.md) records the answers for each week. Write or correct the entry first. If the entry could be moved to another topic by changing the nouns, it is not an answer yet.

Two tests of the finished handout:

- **Exchange test.** Take the opening paragraph and the order of ideas, and replace the subject by last week's subject. If the text still works, it teaches a format and not this topic.
- **Next-day test.** Close the handout and say what the idea is in two sentences, then derive one result of the week from them. If the handout does not make that possible, the idea is missing, however complete the results are.

A pass over many handouts that makes the same kind of change to each one is a warning sign, because it exchanges one formula for another.

## The reader follows a search, not a result

Aaron, 2026-12-23, about a version that was correct, short and well laid out: "Nothing walks the reader through the story, the exigence, the motivations, the intuition required." In the days before, a pass over both repositories had replaced most of the questions in the text by statements (Math 110 went from 134 questions to 16, Math 54 from 169 to 28), and with the questions went the reasons. This section has priority over every rule about brevity.

- **Begin with a need.** Before a definition, theorem or tool, the reader has a problem that cannot be solved, or can be solved only with much work, without it. The text says what we want, what we can do so far, and where that stops.
- **Ask the question that a thinking person would ask at this point, and let the text work on it.** "What could the line before the last one be?" "Which of these can we compute without knowing the basis?" The answer is a calculation, an attempt or an example, and usually leads to the next question. (A question that is answered at once by one word is not of this kind. Neither is a clipped question that would fit any topic: "What goes wrong?", "Which one?", "Do we need a new idea?", "Is this a contradiction? Not yet." A question names the object that it asks about, or the statement takes its place. Aaron, 2026-12-23, about exactly this kind of language.)
- **Show attempts that do not work** when a reader would try them, and say what we learn from the failure.
- **A tool enters at the moment when it is needed,** with the reason why it is the natural thing to try, and is stated in general only then. Afterwards say what else it is good for, with a second small example, and use it again later with a link to the first use.
- **Say what made us think of it.** Connect the words in the problem with the idea: "not a square" with bounding between two squares, "infinitely many" with a finite list, "for every vector" with a basis, "closest" with a right angle.
- **After the solution, look back** in one or two sentences: which step decided it, and which hypothesis was used where.

The test: cover the next paragraph and ask why the next step is taken. If the text so far does not make a reader want it, something is missing.

## What to learn from other teachers

Aaron has named several teachers. Each is good at something different, and each is a source of moves to consider when the topic calls for them.

- **Evan Chen, Paul Zeitz**: show how a solver finds the first step, including attempts that fail. This course teaches problem solving, so they come first. A solution without the way to its first step teaches only that the problem is solved.
- **Tom Leinster** (*Galois Theory*, [arXiv:2408.07499](https://arxiv.org/abs/2408.07499)): tries to prove the wanted statement, sees what fails, and makes that the definition. Suits definitions that look arbitrary (normal, generalized eigenvector, linear independence).
- **BetterExplained**: rebuilds an idea from an everyday quantity until the formula is what one would have written down. Suits formulas that are usually memorized (correlation, variance, the determinant).
- **3Blue1Brown**: one picture that is transformed until the statement is visible. Suits geometry (projection, linear maps, eigenvectors, change of basis).
- **Engel**: puts the idea in one paragraph and then twenty problems that need it in different disguises. Suits invariants, coloring, the extremal principle.

Do not imitate one of them across a whole course, and do not copy text.

## Requirements that hold for every topic

These protect the reader. None of them says how to teach.

- **Nothing is used before it is defined**, and no formula, condition or definition appears before the reader can see what it is for.
- **Complete.** Every result, trick and edge case that can be examined is there, and every claim within the course is proved. When a proof needs a later week or a university course, say so in one plain sentence.
- **Inside the course.** The vocabulary and notation of the course books and of `course-profile.md`.
- **Prerequisites come first**, in Section 1, when earlier material is used.
- **Figures show the mechanism**, with checked numbers, after the text they illustrate, and the text does not describe what the figure already shows.
- **Exercises** for the reader have answers in `solutions.tex` and never give away a graded problem. Add one where the reader should do a step themselves, and only there.
- **Solutions are walkthroughs**: what a solver notices, why the method applies, each step justified, the answer stated.
- **References are links.** Every theorem, definition and example that is named is linked (`\ilink` in the packet, `\xlink` across weeks). A method that a later problem depends on gets a named subsection of its own.
- **A sketch is not a proof.** When a key step is left to a higher course, say so, and do not end with a proof symbol.
- **Technique sheets give the general method** with parameters and its variants; a numerical case is only a check.
- **A worked problem is worked on in front of the reader.** After the statement, ordinary text goes from the words of the problem to an idea: what the last line but one could be, what small cases show, what was tried and why it stopped, where the tool comes from. The solution is then written down once, as it would be handed in. No "Investigation." and "Proof." labels and no fixed sequence of parts.
- **Ideas are collected through the course.** Each week ends its sections with a list that begins with the words of a problem and names what to try (the `shortcuts` box). Olympiad training is mostly this: connecting the statement, or a reformulation of it, with a tool. [The list of ideas](ideas.md) records every idea with the place where it was introduced; later weeks link to it when they use it again.
- **The same look as the Berkeley handouts.** `templates/handout.sty`, `templates/figure-ink.sty` and `scripts/check_handout.py` are copies of the Berkeley files apart from the link macros, `probcont` and the link check. A packet does not redefine arrow tips, axis styles or `\S` in its preamble, defined terms use `\vocab`, and figure labels are `\footnotesize`. Before a packet is finished, put its pages beside a Berkeley handout and compare them.

## Titles and labels

Aaron, 2026-12-23: "Still seeing a lot of ai slop language, especially in subtitles across all courses." The rule covers subtitles, headings, box titles, names of proof steps, bold labels in shortcuts and formula sheets, table headers, and titles in figures.

- **A title names the object, the result or the method, as the index of a textbook does**: "The Spanning Set Theorem", "Normal operators", "Parity by pairing", "The area of a triangle from its side lengths". A theorem title may be the short statement of the theorem ("Distinct eigenvalues give independent eigenvectors").
- **No explanation after a colon.** "Pairing: is a number of things even or odd?" is a title and a lecture. The title is "Parity by pairing", and the question belongs in the text.
- **No questions, slogans or teasers**: "One vector at a time", "One number decides the rest", "Which factor to differentiate", "When the original integral returns", "Trust the docstring".
- **No figurative verbs or nouns**: peel off, survive, split on, drop, force, trap, skeleton, recipe, anatomy, router, tipping point.
- **No packaging words**: modular, core, key, canonical, fastest, instant, at a glance, one-shot, patterns, workflow, gotcha, edge-case trade-offs.
- Links repeat the title, so a title that is renamed is renamed in every link.

The test: could a reader who has not read the section find it from this title in the table of contents? `check_titles` in `scripts/check_handout.py` finds the common patterns; it does not replace reading the list of all titles of a handout once, by itself, before it is published. Titles on the instructor's own exams and review sheets stay as the instructor wrote them.

## Sentences

- Say what is true, in the words a person who understands it would say aloud. Give the reason next to the step it supports.
- Literal statements. No metaphors, no personified theorems, no invented names.
- Say a thing once. Do not announce a box and then repeat it, and do not close a paragraph by restating it.
- Links go on words of the sentence. Repeat the noun instead of "this" or "the second" when another sentence stands in between.
- Spend words where a reader would get stuck.

What must not appear: a passage that says what people get wrong and then gives the right idea ("students often confuse", "it is tempting to", "most people think", "it may seem", "the key insight is"): state the correct fact and its reason, or show the example that decides it. Aaron, 2026-12-22, about exactly this. Knowing where a topic is difficult decides where the explanation is longer. It is never written in the handout. Also not allowed: commentary on the handout (what is coming, how hard or important something is); verdicts without reasons (*powerful*, *key*, *crucial*, *elegant*); question, one-word answer, explanation; pairs of clipped matching sentences; strings of sentences beginning with "So", "But", "And"; an "if …, then …" attached by a colon; "not X but Y" for effect; a closing moral; and dense paragraphs that define four terms at once because they fit on the page.

When a passage reads badly, write it again from the topic. Replacing phrases has never fixed one.

[Voice anchors](voice-anchors.md) has before-and-after examples.
