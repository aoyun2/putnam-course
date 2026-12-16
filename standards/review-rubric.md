# Independent Cold-Read Review Rubric

Run an independent cold-read pass (from a fresh reader's perspective, separate from drafting) on every new or revised packet, recording `PASS` on each item in `src/weekNN/audit.md` before shipping:
1. **Story:** Does the handout follow the ideas the way they were found, from the problem their creators faced to the general result, with the motivation in the text and no Motivation boxes ([writing core](writing-core.md))? Are the historical claims checked?
2. **Picture, idea, proof:** Where an argument has a picture, does it come first? Does each step state its main idea in notation, then prove it? Is every confusing idea drawn?
3. **Language:** Math when math is more digestible, English when English is more digestible (including figure labels and captions); every sentence passes the cold-reader "what do you even MEAN?" test with zero mechanical word-swaps, metaphors, AI tics, or filler.
4. **Complete:** Every result, proof, example, edge case, trick and exercise the course needs is present; every cited result is named and linked; no forward references.
5. **Layout & Cutoffs:** Visually inspect every rendered page at reading zoom (`96–110 dpi`) and every changed figure at `240 dpi` tight-crop zoom: zero split property lists (`(a)–(e)`, `1.–4.`), zero stranded headings or trailing colons, zero caption widows, zero right-margin overflows, zero blank-space gaps.
6. **Automated Gate (`verify_all.py`):** `python -B scripts/verify_all.py src/weekNN` exits `0` with `0 findings` (covering LaTeX/PDF checks, ink DPI $\ge 550$, no stray `src/weekNN/*.pdf`, and freshness), and every computed number or proof step was verified.
