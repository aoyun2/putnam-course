# Voice Anchors: Eradicating Subtle AI Prose

Adapted from `aoyun2/berkeley`. Surface buzzword blacklists and automated linters catch only naive AI habits (*delve*, *pivotal*, *moreover*). Modern language models — even with clean lint scores — leave deeper stylistic fingerprints that alert an expert human reader immediately.

## Why Blacklists and Linters Fail

1. **Telling a model "do not sound like AI" fails.** Negative-only constraints trigger the pink-elephant effect and push the model toward a different uniform fallback register (`plainly`, `quietly`, `nothing`, `yields`, `automatic`). Positive, human-written calibration exemplars shift vocabulary, syntax, and clause rhythm far more strongly.
2. **Compressed LLM syntax survives linting.** Once buzzwords disappear, five deep fingerprints remain:
   - **Tense backshifting in mathematics:** writing *"assumed $f$ equaled..."* or *"showed $P(x)$ was..."* instead of the timeless mathematical present (*"assumed $f$ is..."*, *"showed $P(x)$ is..."*).
   - **Textbook-shorthand predicates:** compressing everyday ideas into dead verbs/adjectives like *automatic*, *yields*, *handles*, *captures*, *ensures*, *guarantees*, *survives*, or stiff nominalized phrases instead of plain spoken chalkboard English (*easy to see*, *gives*, *forces*).
   - **Agentless nominalizations as sentence subjects:** opening with *"The derivation above assumed..."*, *"This construction guarantees..."*, or *"The picture is encouraging:"* instead of *"We assumed..."* or starting directly from the math.
   - **Metronomic cadence and register flatness:** uniform medium-length sentences of similar clause depth. Real mathematical expositors (Evan Chen in *OTIS Excerpts*, Paul Zeitz in *The Art and Craft of Problem Solving*) mix blunt 4–6 word turns with precise multi-clause steps.
   - **Pre-figure spoilers, figure narration, and unrequested framing:** writing *"The picture is encouraging"* before a plot, *"In that plot..."* repeating what the reader sees in the figure, *"Our main question is simple:"*, or textbook-style section wrap-ups.

## Contrastive Calibration Pairs

| AI-ese (never write this way) | Human chalkboard voice (write this way) | Why the change matters |
|---|---|---|
| "The derivation above assumed $f$ equaled an infinite series, which is not automatic." | "Earlier we assumed $f$ is an infinite series, which is not easy to see." | Active subject (*we*), timeless present tense (*is*), spoken English (*easy to see*, never *automatic*). |
| "Replacing the variables makes the condition completely linear." | "Expanding clears the nonlinear constraint and pulls the unknowns out front." | Unpacks the real mechanism instead of hiding behind compressed jargon. |
| "The pigeonhole principle handles the leftover residues." | "By the pigeonhole principle, two leftover residues match." | Never personifies a theorem (*handles*, *says that*, *tells us*, *decides*). |
| "Induction yields the bound $a_n \le 2^n$." | "Induction gives $a_n \le 2^n$." | Everyday spoken verb (*gives*) instead of textbook *yields*. |
| "A product of a sine times a cosine integrates to zero." | "Since $\sin x\cos x$ is odd, $\int_{-\pi}^\pi \sin x\cos x\,dx = 0$." | Uses math notation directly where math is clearer than English. |
| "In that plot, the points lie below the curve." | Label the points directly inside the figure and delete the narration. | Cuts words describing what the reader already sees. |
| "Wait---why stop there? Our main question is simple:" | State the question directly on line 1. | Cuts performative interjections and throat-clearing. |

## Mandatory 3-Stage Anti-AI-Voice Pipeline

Whenever authoring or rewriting a handout, technique sheet, review packet, or solution, execute these three stages in order:

1. **Stage 0 — Prime context before drafting:** Read `standards/writing-core.md` and this file (`standards/voice-anchors.md`) immediately before writing prose.
2. **Stage 1 — Two-stage chalkboard drafting:** Outline the goal, concrete example, key hurdle, and proof steps in terse notes first. Then write the prose aloud as if standing at a chalkboard explaining the idea to a sharp teammate—present-tense for math, uneven in sentence length, zero textbook padding.
3. **Stage 2 — Separate-context adversarial chalkboard critic:** Run a fresh review pass (with no memory of drafting) reading `standards/writing-core.md` and `standards/voice-anchors.md`. Read every sentence aloud and rewrite from scratch any sentence with backshifted math tense (*equaled*), compressed textbook predicates (*automatic*, *yields*, *handles*, *captures*), dead nominalizations, uniform cadence, English math paraphrases, personification, or figure narration, then confirm zero dropped mathematics.
