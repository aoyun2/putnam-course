# Writing core

Aaron, 2026-12-14. Every rule below is a rule for **how to think about writing a packet**—grounded in how Evan Chen thinks in *OTIS Excerpts* and Paul Zeitz investigates in *The Art and Craft of Problem Solving*—never a mechanical rule, template, or post-hoc checker gate for finished prose.

1. **Start from the goal and leverage, never from a definitional triviality.**
   Before designing a section, ask: *what is our GOAL with this concept or method—what does it ACCOMPLISH, and what hard thing does it MAKE EASIER?* Never waste an opening on dry facts, obvious properties, or flaws of a previous definition (for example, opening bases with *"a spanning set can contain redundant vectors"* misses the point). Lead with the capability that changes how the reader solves problems—decomposing vectors uniquely into a coordinate system tailored to the problem, splitting an operator into directions where it acts as scalar multiplication, turning an absence into a concrete object to compute with, or collapsing a size-$n$ problem into a single local step. Build every definition and theorem around achieving that goal.

2. **Think top-down from what the reader already knows.**
   Stay inside the mind of a reader who has only read up to the current sentence. Never refer to a term, symbol, construction, or theorem before earning and defining it; earn each piece from what came above so the exposition flows strictly top-down.

3. **Put depth where the real difficulty lives.**
   Whenever you introduce a definition, term, or trick, ask: *"why would a sharp student think to put that there?"* Unpack those genuine conceptual leaps honestly (for instance, why a constant term is needed so a trig sum is not forced to have average value $0$, or why multiplying by $\cos x$ turns $\cos x$ into $\cos^2 x\ge 0$ while keeping cross integrals $0$). Once the core hurdle is cleared, trust the reader and move briskly past routine algebra without repeating the same point across extra boxes.

4. **Golden rule: choose the clearest medium.**
   Use math when math communicates the point more clearly, and use English when English is more readable. Apply the exact same judgment across every discipline—whether choosing between an equation, Python/Gleam/SQL/R code, a statistical expression, or plain English prose.

5. **Words are precious; time is precious.**
   Every sentence must earn its place by causing a helpful realization or advancing the argument. Do not waste the reader's time on mundane facts, throat-clearing, meta-commentary, or obvious remarks that teach nothing new. Treat awareness of *Wikipedia: Signs of AI writing* (inflated significance, forced contrasts, performative interjections, mechanical symmetry, and summary wrap-ups) purely as an internal thinking discipline—never as a rigid checklist over prose.

6. **Keep rigor in the math, not fog in the prose.**
   Take Evan Chen's *"won't get too technical"* habit from *OTIS Excerpts* seriously: keep every definition, hypothesis, and proof completely rigorous, while explaining the intuition in plain, everyday English you would actually say aloud at a chalkboard. Never compress a simple concrete idea into dense textbook-speak (for example, do not write *"makes the unknown coefficients completely linear"* when the real point is *"the unknown shift $\varphi$ is stuck inside $\sin$, so expanding it pulls both unknowns out front as plain numbers we can solve for"*).

7. **Write what you would actually say aloud at a chalkboard (eradicate subtle LLM-ese).**
   Follow the 3-stage pipeline and contrastive pairs in [voice anchors](voice-anchors.md) before and after every packet: prime context with human exemplars before drafting, draft structure before prose, and run a separate-context chalkboard critic afterward. Write mathematics in the timeless present (*"assumed $f$ is..."*, never *"equaled"*), replace compressed textbook predicates (*automatic*, *yields*, *handles*, *captures*, *ensures*) with plain spoken verbs (*easy to see*, *gives*, *forces*), lead with human agency (*we*), vary sentence length naturally instead of writing metronomic blocks, and omit pre-figure spoilers or figure narration.
