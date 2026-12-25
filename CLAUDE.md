# Repository instructions

This repository is the public website and the sources of the Olympiad and Putnam Problem Solving course. The course conventions follow Aaron's Berkeley handouts repository (`aoyun2/berkeley`): its standards, templates and ink figures were copied here and adapted.

Read [the course profile](course-profile.md) and [the course standard](standards/course-standard.md) before creating or revising course material. For handouts, problem sets, quizzes, tests, solutions and figures, also follow [the writing core](standards/writing-core.md), [voice anchors](standards/voice-anchors.md), [the 3-gate skill](.claude/skills/packet-3gate/SKILL.md) (Spine Lock $\to$ Blunt Student $\to$ Visual Razor), [the handout standard](standards/handout-standard.md), and [the LaTeX skill](.claude/skills/course-latex/SKILL.md). These documents are the authoritative requirements. When the corresponding files in `aoyun2/berkeley` have changed, carry the changes over before building, unless they concern only a Berkeley course.

## Layout

- `src/weekNN/notes.tex` (the week's handout), `solutions.tex`, `pset.tex` (the graded set posted on Classroom), `audit.md`.
- `weekNN/notes.pdf`, `solutions.pdf`, `pset.pdf`, and `quiz.pdf` once the quiz has been given: the built PDFs that the website links to.
- `templates/`: `evan.sty`, `handout.sty` (link macros point at this site), `figure-ink.sty`, and the handout and solutions templates.
- `samples/ink-figures/`: reference ink figures.
- `src/syllabus.tex`, `index.html`, `README.md`: the syllabus, the schedule page and the repository description.
- `tex/`: the older style files, kept so the syllabus, quiz and submission template still build.
- `pdfjs/`: the PDF viewer the website opens PDFs in (links: `pdfjs/web/viewer.html?file=../../weekNN/notes.pdf`, new tab).

## Required workflow

1. Establish the week, its sources (book sections and problem numbers), learning objectives, prerequisites from earlier weeks, and the graded set. Record missing evidence rather than inventing coverage.
   - Take the week's items from [the topic checklist](standards/topic-checklist.md). The handout covers every item: statement or definition, proof, worked example, traps.
   - Read every cited section of the week's sources, including its worked examples and exercises, and the standard handouts on the week's topic (see "Sources swept" in the checklist), and list each named result, classic problem, technique or trick they use. Add any that the checklist lacks to the checklist and to the handout. Nothing in the week's sources may be left out.
   - Every worked example in the cited sections appears in the handout (as an example, or adapted with its source given).
   - Every exercise in the cited sections is used: in the graded set, in the extra practice (with a hint and a published solution), or deferred to a named later week whose topic it needs (recorded in the checklist under that week).
   - In `audit.md`, list every checklist item with the anchor that covers it, and every worked example and exercise of the cited sections with where it went.
2. Preserve required mathematical detail. When revising, never delete existing content (problems, examples, sections); add alongside it unless Aaron asks for a removal. Keep every handout self-contained (define outside concepts on first use and name every cited result instead of bare numbers), follow the canonical notation table in `course-profile.md`, follow [the writing core](standards/writing-core.md) for how to think about writing packets, read and extend [the list of ideas](standards/ideas.md), and keep Section 1 lean. Before writing, work out the week's topic (its idea, what is difficult about it, what kind of teaching follows) and write or correct its entry in [the topic notes](standards/topic-notes.md); every week is taught in the way its topic needs, never by a fixed scheme.
3. Draw a V4-inked figure whenever an idea is geometric, combinatorial, graph-theoretic, or structural (never 3+ dense text-only pages when a visual model exists). Use `templates/figure-ink.sty` as the LaTeX skill describes. Attach shading, arrows and braces to named matrix cells and node anchors, never to guessed coordinates. Verify every figure's geometry or data by computation, and inspect every changed figure at both 240 DPI tight-crop zoom and 96–110 DPI full-page reading zoom. Before the packet ships, open every sheet of `python -B scripts/check_figures.py --sheet <folder outside the repository>/fig.png <file>.pdf` and answer the questions in the handout standard ("Look at every figure before it ships"); a clean checker run does not replace this.
4. Run `python -B scripts/verify_all.py src/weekNN` (and across the repo before finishing — `0 findings` required, also enforced automatically by `.githooks/pre-commit` and `.github/workflows/check.yml`). Verify every computation and quoted problem statement, complete an independent cold-read pass against [the review rubric](standards/review-rubric.md), and record commands, rubric status, and results in `src/weekNN/audit.md`.
5. Check for answer leakage on graded work (handout standard 5b) in everything committed to `main`.
6. For packets using `figure-ink`, build with `python -B scripts/ink_figures.py src/weekNN/<file>.tex`, copy the built PDFs from `src/weekNN/` to `weekNN/`, and delete `src/weekNN/*.pdf` (for plain packets, compile LaTeX twice from `src/weekNN` with `TEXINPUTS=.:../../templates//:`). Inspect every page and remove compilation scratch files.
7. Review the diff and commit only task files. Commits: author `Aoyun <70720711+aoyun2@users.noreply.github.com>`.
