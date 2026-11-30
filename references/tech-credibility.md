# Tech credibility

Technical readers verify. They notice hype, missing methods and cherry-picked numbers. Credibility is the product.

## Rules
1. **Show your working.** Code, config, query, command, log. If the reader cannot see it, they assume it is thin.
2. **Make it reproducible.** State language, runtime, library and OS versions, dataset or load, hardware. A repo or gist link beats a screenshot.
3. **Benchmarks need method.** What you measured, how, how many runs, on what, against what baseline. Report the spread, not just the best run. Say what you did not measure.
4. **Name the trade-offs.** Every choice costs something. Add "When not to use this" to every recommendation.
5. **Label certainty.** "I measured", "I believe", "I read that" are different claims. Use the right one.
6. **Credit sources.** Link the paper, docs, issue or person you learned it from. Do not present others' ideas as yours.
7. **Fair comparisons.** Compare against the best alternative configured properly, not a straw man. No naming or mocking people or companies; critique ideas and decisions.
8. **Corrections in public.** If you were wrong, edit and add a visible "Update:" or "Correction:" line. It raises trust.
9. **No fake urgency or income claims.** Not "learn this or be replaced", not "this made me $X" without proof.
10. **Disclose** sponsorship, affiliate links, employer relationships and early access.

## Security, privacy and IP
- Never publish keys, tokens, passwords, internal URLs, customer data or personal data. Blur screenshots; rotate anything that leaked.
- Check employer policy and any NDA before sharing work details. Generalise or recreate the problem in a toy project when unsure.
- Check licences of code you quote or adapt; give attribution.
- Do not publish exploit details for an unpatched vulnerability. Follow responsible-disclosure norms.
- Test code and commands from a clean environment before publishing.

## Show-the-work formats that perform with technical readers
- A diff or before/after of code or config
- A flame graph, query plan, trace or metrics graph with a short caption
- An architecture diagram with decisions annotated
- A short screen recording of the thing running, with the command visible
- A decision log: Decision, Options, Choice, Why

## Tone for this audience
Direct, modest, precise. Humour is welcome, hype is not. Admit what you do not know. Use "I" for experience and "you" for the lesson.

## Credibility checklist
- [ ] Every number has a method or a source
- [ ] A reader could reproduce the main result
- [ ] Trade-offs and limits are stated
- [ ] Nothing secret or private is visible
- [ ] Others' work is credited
- [ ] Opinions are labelled as opinions
