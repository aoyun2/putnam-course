# Voice Anchors: Eradicating Subtle AI Prose

Adapted from `aoyun2/berkeley`. Every anchor below is a **thinking lens for how to approach writing**, never a mechanical find-and-replace rule. Surface buzzword blacklists and automated linters catch only naive AI habits (*delve*, *pivotal*, *moreover*). Modern language models — even with clean lint scores — leave deeper stylistic fingerprints, and mechanical word-swaps only make those fingerprints weirder.

## Why Blacklists and Mechanical Swaps Fail

1. **Telling a model "do not sound like AI" fails.** Negative-only constraints trigger the pink-elephant effect and push the model toward a different uniform fallback register (`plainly`, `quietly`, `nothing`, `yields`, `automatic`). Positive, human-written calibration exemplars shift vocabulary, syntax, and clause rhythm far more strongly.
2. **Blind word-swapping produces gibberish.** Turning *"assumed $f$ equaled an infinite series ... neither of which is automatic"* into *"assumed $f$ is an infinite series ... neither step is easy to see"* swaps `equaled` $\to$ `is` and `automatic` $\to$ `easy to see` without fixing the underlying thought, leaving a reader asking *"what do you even mean?"* When a sentence is muddy or textbook-stiff, discard it and state the concrete mathematical point from scratch.
3. **Compressed LLM syntax survives linting.** Once buzzwords disappear, five deep fingerprints remain:
   - **Vague compressed claims instead of concrete steps:** hiding two real unproved assumptions inside textbook shorthand instead of naming what is still missing.
   - **Textbook-shorthand predicates and backshifted math tense:** leaning on compressed words like *automatic*, *yields*, *handles*, *captures*, *ensures*, *guarantees*, or past-tense math statements instead of thinking through the mathematical action in plain present tense.
   - **Agentless nominalizations as sentence subjects:** opening with *"The derivation above assumed..."*, *"This construction guarantees..."*, or *"The picture is encouraging:"* instead of *"We assumed..."* or starting directly from the math.
   - **Metronomic cadence and register flatness:** uniform medium-length sentences of similar clause depth. Real mathematical expositors (Evan Chen in *OTIS Excerpts*, Paul Zeitz in *The Art and Craft of Problem Solving*) mix blunt 4–6 word turns with precise multi-clause steps.
   - **Pre-figure spoilers, figure narration, and unrequested framing:** writing *"The picture is encouraging"* before a plot, *"In that plot..."* repeating what the reader sees in the figure, *"Our main question is simple:"*, or textbook-style section wrap-ups.

## Contrastive Calibration Lenses

| Stiff / fuzzy habit to recognize | Clear chalkboard thinking | Why the rethink works |
|---|---|---|
| "The derivation above assumed $f$ equaled an infinite series, neither of which is automatic." | "We made two big assumptions: that $f(x)$ equals an infinite series, and that we can integrate it term by term. We have no proof of either yet." | Discards the whole foggy sentence (never a mechanical swap to *"is easy to see"*) and names the exact two unproved steps. |
| "Replacing the variables makes the condition completely linear." | "Expanding clears the nonlinear constraint and pulls the unknowns out front." | Unpacks the real mechanism instead of hiding behind compressed jargon. |
| "The pigeonhole principle handles the leftover residues." | "By the pigeonhole principle, two leftover residues match." | Never personifies a theorem (*handles*, *says that*, *tells us*, *decides*). |
| "Induction yields the bound $a_n \le 2^n$." | "Induction gives $a_n \le 2^n$." | Everyday spoken verb (*gives*) instead of textbook *yields*. |
| "A product of a sine times a cosine integrates to zero." | "Since $\sin x\cos x$ is odd, $\int_{-\pi}^\pi \sin x\cos x\,dx = 0$." | Uses math notation directly where math is clearer than English. |
| Label `(b) the three terms of $f$ times $\cos x$` and `$2\cos x\cdot\cos x$: integral $2\pi$` | Label `(b) terms of $f(x)\cos x$` and `$\int_{-\pi}^\pi 2\cos^2 x\,dx = 2\pi$` | Writes figure labels and captions in clean math whenever math is faster to read than English. |
| "In that plot, the points lie below the curve." | Label the points directly inside the figure and delete the narration. | Cuts words describing what the reader already sees. |
| "Wait---why stop there? Our main question is simple:" | State the question directly on line 1. | Cuts performative interjections and throat-clearing. |
| `Example (Lines kept and lines moved)` | `Example (Invariant lines in \RR^2)` or name the specific matrix | Avoid symmetrical cute AI example/section titles and personifying phrases (`keeps a line`). |
| 6-line English wall defining Markov transition probabilities & $Pp$ with no diagram | Draw the directed state graph (`figure-ink`) + crisp math ($p\mapsto Pp$) with minimal English glue | Reduce English: picture $\to$ math $\to$ English only as connective glue. |

## Mandatory 3-Gate Asymmetric Loop (Spine $\to$ Blunt Student $\to$ Visual Razor)

Whenever authoring or rewriting **any** study surface—weekly notes, technique sheets, review packets, mock quizzes, or solutions—run these three asymmetric gates in order (see `.claude/skills/packet-3gate/SKILL.md` for copy-pasteable prompts):

1. **Gate 1 — Spine Lock (before writing any LaTeX):** Before drafting prose, the Teacher writes a ~15-line spine: *(a) Desire* (why do we want this representation/tool—what becomes easy?), *(b) First guess / concrete case* (worked cleanly on a concrete example), *(c) The real "WHY"* (the conceptual heart explaining why the guess works—never demoted to a technical patch), *(d) Edge cases / trap cases*. A fresh-context **Skeptical Student** attacks *only* the flow, motivation, forward references, and whether the conceptual heart is buried. Lock the spine before writing a single sentence of LaTeX.
2. **Gate 2 — Adversarial "Blunt Student" on the Draft (capped at 2 rounds, net-zero bloat):** Run a fresh subagent with zero memory of drafting, given *only* `standards/writing-core.md`, this file, and the finished `.tex` source (never the Teacher's planning notes). Enforce three opposing 0–10 penalties (**must score $\le 2$ on ALL THREE** per block): (a) **Comprehension penalty** (zero praise, zero pretraining gap-filling; flag *"what do you even MEAN?"*, *"throughout WHAT?"*, unlinked course references, and missing *"WHY"*); (b) **Boredom / Wall-of-Text penalty** (flag 5+ line prose dumps, bloated `\ii` items, or symbol lists that belong inline beside their formulas or in split bullets); (c) **Exam Utility / Anti-Vibecode penalty** (flag cryptic abstract meta-notation boxes, misplaced forward-ref time-savers, cute symmetrical AI titles, and standalone `\section{Definitions}` dumps). State only the defect—never prescribe word-swaps so the Teacher rethinks muddy or bloated passages from scratch under a flat-or-shorter word budget.
3. **Gate 3 — Cold Visual + Razor Editor (inspects rendered PDF PNGs, not `.tex`):** Inspect the rendered reading-zoom contact sheets (~100 DPI) and tight-cropped figures (~240 DPI) to catch ugly display-math splits, floating punctuation (like `\quad ?`), awkward indentation, cramped labels, cutoffs, and any prose narrating what the figure already shows.
