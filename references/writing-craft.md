# Writing craft and the editing pass

## Principles (from Orwell, Strunk and White, Pinker, Ann Handley, Gary Provost, Julia Evans)
1. **Write for one person.** Pick a real reader and answer their next question.
2. **Plain words.** Use the short word. Never use a long word where a short one does.
3. **Concrete over abstract.** "The query took 4 seconds" beats "performance was poor".
4. **Active voice and strong verbs.** "The cache removed 60 percent of calls" not "calls were reduced by the implementation of a cache". Passive is fine when the actor does not matter.
5. **Cut.** If a word can go, it goes. Remove warm-ups, repeated points, hedges stacked on hedges.
6. **Vary rhythm.** Short sentences punch. A longer one can carry a thought through its steps and land it. Monotone reads as robotic; vary on purpose.
7. **Say it like you would to a colleague.** Contractions are fine. Read it aloud.
8. **One idea per paragraph, one idea per line on social.**
9. **Explain, do not impress.** Clarity is the signal of expertise to this audience.

## The editing pass (do all, in order)
1. **Hook:** rewrite the first line last. Is it the strongest line in the post?
2. **Structure:** does each paragraph cause the next? Move the payoff up if it is buried.
3. **Cut about 20 percent:** filler, repeated points, intro sentences that restate the title.
4. **Concrete swap:** find three abstract phrases, replace each with a specific example or number.
5. **Jargon check:** every term your reader might not know is defined or removed.
6. **Verb check:** underline "is", "are", "was", "be" sentences; recast the weak ones.
7. **AI-tells sweep:** use the AI-tells list.
8. **Read aloud:** fix anything you would not say or that makes you run out of breath.
9. **Proof check:** list every claim; each has proof, or is marked as opinion or experience.
10. **Formatting:** short lines, whitespace, no wall of text; one list at most.

## Technical writing specifics
- **Show the minimal working example first,** then the explanation.
- **Code is copy-pasteable and tested.** State language, runtime and library versions. Say what output to expect.
- **Show the failing case too.** The error message teaches as much as the fix.
- **Name the trade-off.** Every technical choice costs something; say what.
- **Define scope:** "This applies to X at Y scale. It does not apply to Z."
- **Use diagrams** for flow and architecture; label every box and arrow. Alt text for every image.
- **Docs structure (Diataxis):** know whether you are writing a tutorial (learning), how-to (task), reference (facts) or explanation (understanding) and do not mix them in one piece.
- **Terminal output:** paste text, not screenshots, when length allows. Screenshots only when the visual layout matters.

## Reading level
Aim for a reader in grade 6 to 8 vocabulary even for expert readers. Experts read faster when words are plain. `scripts/lint_draft.py` gives a rough reading-grade hint; trust your ear over the number.

## Voice
Match the user's voice profile for rhythm, vocabulary and humour. Never copy sentences from their samples; match the rhythm and word choice.
