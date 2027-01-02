# Document kinds

Each document has one dominant kind. Pick it from what the reader is doing when they open it; the profile's parts still apply (see [profiles/](profiles/)), and each kind below says what it adds or changes. A profile can narrow which kinds fit. A profile's own parts win over a kind's, and the owner's constraints ("keep it short") win over both: keep the kind's parts that the constraints leave room for. The first four follow Diátaxis ([compass](https://diataxis.fr/compass/)).

| Reader is... | and needs to... | Kind |
| --- | --- | --- |
| Studying | understand why or how something works | Explanation |
| Working | get a specific task done | How-to |
| Studying | learn a skill by doing it once | Tutorial |
| Working | look up a fact | Reference |
| Deciding | choose between options | Decision / proposal |
| Catching up | learn what happened or what was found | Report / findings |

When a document drifts into a second kind (a tutorial that stops to list every option), move that part to its own document or an appendix and link to it.

## Explanation

- Opening: the idea in one or two sentences, then why it matters to this reader.
- Body: context, causes, trade-offs, alternatives, connections to what the reader knows. Prose carries argument and nuance; diagrams carry relations.
- No step-by-step instructions; link to the how-to instead.

## How-to

- Title names the task ("Rotate the API key"), opening states the result and the prerequisites.
- Body: numbered steps, one action each, with the expected result after the steps where it can go wrong.
- Covers the real-world variations the reader will hit; skips teaching the concepts behind them.
- Close: how to verify it worked, and what to do if it didn't.

## Tutorial

- Opening: what the reader will have built or done at the end, and what they need before starting.
- Body: one path that works, numbered steps, a visible result at each stage so the reader knows they are on track.
- Minimal explanation inline; link out for the why.
- Close: what they learned and where to go next.

## Reference

- Structure mirrors the thing described (one section per command, endpoint, field, or option), in a predictable order.
- Tables for items that share attributes; a short example for each entry.
- Neutral and complete; no argument, no tutorial.

## Decision / proposal

- Opening: the recommendation or decision, and who decides by when as the owner stated it; an unknown decider or date is an open question.
- Body: the problem, the options compared on the same criteria (a table), the recommended option and why, costs and risks.
- Close: the decision needed from the reader, open questions, and what happens next.
- A recorded decision states who decided and when, as the owner stated it; an undecided point stays an open question.

## Report / findings

- Opening: the main findings and what they mean for the reader, before the method.
- Body: findings each with their evidence (data, chart, quote, test result); the method short, or in an appendix.
- Separate what was observed from what is inferred.
- Close: recommendations or next steps, and limits of the evidence.
