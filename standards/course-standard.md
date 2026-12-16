# Course standard

This document defines requirements for the Olympiad and Putnam Problem Solving course. It is adapted from the course standard of Aaron's Berkeley handouts repository (`aoyun2/berkeley`); carry later changes there over here unless they concern only a Berkeley course. Use `handout-standard.md` for written instruction and figures. Record conflicts and resolve them using Aaron's instructions and the syllabus.

## Course and packet scope

Maintain a course profile with the dates, source books (and where the private copies are), syllabus version, topic sequence, prerequisites, assessment formats, and publication restrictions. Distinguish verified source requirements from author choices.

Store this profile at `course-profile.md` in the repository root. It records `publish_solutions` with its scope and the reason. Automation must check the profile before adding solution content. Everything on `main` is published by GitHub Pages; validate what is actually committed, not only what is linked.

For each packet, record in `audit.md`:

- The week or review interval and the source sections actually examined (book, section and problem numbers).
- Observable learning objectives: what the student should explain, derive, implement, debug, or interpret independently.
- A mapping from each required objective to instruction, a worked example where needed, and an independent practice opportunity. Identify omissions explicitly.
- Coverage of `standards/topic-checklist.md`: every item for the week with the handout anchor that teaches it, and every named result, technique or trick found in the week's sources that was added to the checklist.
- Prerequisites and new terminology. Restate only the earlier facts needed for the task.
- Provenance (book number and original competition) and status of every problem: graded, extra practice, or used as a worked example; and whether its solution may be published yet.
- Validation evidence and unresolved findings, with severity and concrete acceptance criteria.

Do not silently substitute generic material for the week's scope. Check every quoted problem statement against the rendered book page or official contest text, and mark anything that could not be checked.

## Instruction and practice

Teach a difficult idea with a concrete example and an explanation of the relevant choices. Follow supported practice with at least one task that requires choosing the method independently. Use a timed mixed set when preparing for an assessment, with a stated time estimate and coverage rationale.

Preserve detail that supports understanding. Remove repeated narration rather than hypotheses or reasoning. Explain a concept fully at its first useful occurrence and refer precisely to it later. A code guide, Idea box, shortcut, or warning is optional when it would merely repeat nearby material. Do not fill a template for its own sake.

Separate exercise prompts from permitted hints and solutions. A task intended to assess method selection must not disclose that method in its title or in an adjacent guide. Guided tasks may provide it, but must be identified as guided.

## Review and release

Review correctness, coverage, instructional sequence, independent practice, and usability separately. State which conclusions are supported by execution or source comparison and which are editorial judgments. Do not describe an untested runtime as verified or repeated agent approval as evidence of student learning.

Record commands, results, visual checks, and limitations. For a missing tool or source, record the blocked check and the exact remaining action. Critical correctness defects prevent a packet from being marked verified.

Inspect the files actually made public (`main`: HTML, PDFs, sources). Follow handout-standard section 5b for graded work. Removing a link does not remove a file from publication. Never commit a book, a scan, or an unposted quiz or test to `main`. Do not silently remove existing public content during an audit; report it and handle remediation within Aaron's scope.

## Website layout

Course pages use the shared `assets/site.css` (`Palatino` serif typography, `60rem` max-width, light and dark mode rules, offset hairline link underlines), carried over from `aoyun2/berkeley`:

- Give the schedule table explicit `<colgroup>` column proportions (`col-week`, `col-dates`, `col-topic`, `col-mat-wide`) so long topic descriptions never crush the `Materials` column.
- Format posted weekly materials (notes, problem set due dates, extra practice solutions, quiz times) as a structured vertical `.mat-list` with non-breaking `.nw` date/time spans, never comma-separated prose breaking mid-phrase.
- Stack `.schedule` rows cleanly on narrow viewports (`<= 720px`) so mobile and split-screen views have zero horizontal overflow (`scrollWidth <= innerWidth`).
- Verify HTML/CSS changes visually in a real browser across desktop (`1280px`), split-screen (`768px`), and mobile (`390px`) in both light and dark color schemes, with zero 404 assets.

## Review, Quiz & Formula-Sheet Blueprint (Worst-Case Standard)

Carry over `aoyun2/berkeley`'s three-layer exam-prep standard whenever building Putnam review packets, technique summaries, or mock quizzes:

1. **Compact Technique / Formula Summaries (`\usepackage[nopink]{handout}`):** Audit 1-to-1 against `standards/topic-checklist.md` so no named theorem, canonical construction, fastest computational shortcut, or degenerate edge case is omitted, define every symbol, term, and convention inline inside the section where it first appears (never a standalone `\section{Definitions}` glossary, `"Throughout..."` prose wall, or unheaded floating table), keep bullets scannable (split 5+ line items), highlight high-leverage concrete shortcuts in `\begin{timesaver}` or `\begin{shortcuts}` callouts without abstract meta-notation, and never cite results without stating/proving or explicitly motivating them first.
2. **Mixed Review & Problem Compendia (Pink theme):** Keep hints strictly separated from problem statements and require unaided method selection across mixed topics rather than giving away the week's method in section titles.
3. **Timed Mock Quizzes / Tests (Pink theme):** Realistic time allocations with complete solutions following [the writing core](writing-core.md) and [voice anchors](voice-anchors.md).
