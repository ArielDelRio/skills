# Profile: sift-idea

- **When it applies**: an idea or proposal to keep as a sift card.
- **Reader**: the owner later, or a teammate triaging ideas; they know the project but not this idea.
- **Language**: the owner's.

An idea may be incomplete. Gaps the owner can't settle now become **open questions** in the card instead of blocking it, and the gap round in Create step 2 is at most one round. When the owner is not available, write unanswered gaps as open questions rather than assumptions, unless the card can't be written without an answer.

## Parts, in order

| Part | Required | Job |
| --- | --- | --- |
| Title | Yes | The idea in a few words, as the card title |
| Problem | Yes | What hurts today, for whom, in one or two sentences |
| Idea | Yes | What to do, in one short paragraph or a short list |
| Why it matters | Yes | The gain, with evidence or a labelled guess |
| Open questions | When there are gaps | Numbered, each one answerable |
| Next step | Yes | One concrete action, and who takes it if known |
| Links | Optional | Known related issues, docs, or cards |

No scope section, contents list, or summary: the card is its own summary.

## Length

Fits on one screen, around 150 words; past that, the idea wants a `general` document linked from the card.

## Sources

Inline links on the claim they support (`[Vitest docs](https://...)`); no numbered sources list.

## Visuals that render

Verified against sift origin/main `93a01d2` (`client/ui/lib/Markdown.tsx`): card bodies render GFM Markdown (tables, task lists, links, images) through `react-markdown` with `remark-gfm`; raw HTML shows as literal text and there is no Mermaid. Use lists, a small table, or a task list; describe a flow as a numbered list.

## Delivery

Add a card only when the owner asked to put it in sift; otherwise hand over the text. Follow sift's tool descriptions when adding (`add_cards`, then `add_tag` or `add_note`).

A card's body can't be changed after creation: `add_cards` adds only cards new to the project, so re-adding the same id leaves the body as it was. Get the body right before adding, and put later corrections or an evaluation in a note with `add_note`. Handing over the text is the reversible form.

## Right parts

Title, problem, idea, why it matters, and next step, plus open questions when gaps remain. These parts replace the ones a kind in [KINDS.md](../KINDS.md) would add. It loses nothing for lacking scope, contents list, sources list, or diagrams.
