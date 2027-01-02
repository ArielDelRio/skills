---
name: write-doc
description: "Write or evaluate a post or document (one page or several, any subject) so it is scannable, complete, and every claim is traceable. Use when the user wants a post, article, guide, proposal, report, or write-up drafted from an idea, notes, or a conversation, or wants an existing document scored, reviewed, or improved."
---

# Write doc

One standard for a post or a multi-page document on any subject: **conclusion first**, no walls of text, no gaps, every checkable claim **traceable** to a source the author opened. Slide decks are out of scope.

Write the document in the owner's language (the one they write to you in, unless they name another). A repo's own documentation standard wins over this skill where they conflict.

Two modes:

- **Create**: an idea, notes, or a conversation becomes a finished document. Follow [Create](#create).
- **Evaluate**: an existing document (file, URL, pasted text, Studio post) gets a score, the reasons, and proposed fixes. Follow [Evaluate](#evaluate). Evaluating is read-only: apply fixes only when the owner asks.

Disclosed reference, read when the step names it:

- [RUBRIC.md](RUBRIC.md): the five criteria with anchors for 0, 1 and 2 points, hard caps, and the evaluator brief.
- [KINDS.md](KINDS.md): how the structure varies for explanation, how-to, tutorial, reference, decision/proposal, and report/findings.
- [DESTINATIONS.md](DESTINATIONS.md): what each destination renders, and how to put diagrams, charts and callouts into it.

## Create

### 1. Understand

Read everything the owner gave, and look up every fact that can be looked up (repo files, docs, earlier messages) instead of asking for it. Extract the **brief**:

- Objective: what the reader knows, decides, or does after reading.
- Reader, and what they already know.
- Scope and non-scope.
- Key points.
- Evidence available.
- Destination (Studio, GitHub, a local file, unknown).
- Dominant kind, from [KINDS.md](KINDS.md).

Done when every brief item has a value or is marked as a gap.

### 2. Close gaps

A **gap** is something only the owner can answer that would change the document: a missing decision, an ambiguous statement, a contradiction, an unsupported claim about their own work. Ask one short numbered round, each question with your recommended answer, so the owner can reply "ok" or correct one line. Ask another round only when the answers open new gaps. With no gaps, ask nothing.

If the owner is not available or says to go ahead, take your recommended answers as **assumptions** and list them when handing over.

Done when every gap is answered or recorded as an assumption.

### 3. Research and record sources

Prefer primary sources: official docs, source code, specs, the original study or dataset. Open each source and confirm it says what the claim says; a search snippet or a summary of the page is not confirmation. Record URL, title, publisher or author, and access date as you go. Repo files: path plus commit.

Sort every claim into one of three labels and keep them distinct in the text:

- **Sourced fact**: cited inline to the exact page.
- **Owner's experience or decision**: attributed, for example "Ariel's decision, 2027-01-01".
- **Inference**: labelled as such ("this suggests", "likely").

When two sources disagree, prefer the more specific and more recent one, and mention the disagreement if the claim matters to the objective. A claim with no source found gets softened, removed, or stated as unverified. Never invent a source or cite one you did not open. Private sources and private information stay out of a public document; ask the owner when in doubt.

Done when every external fact, number, quote, and claim about how a tool behaves has an opened source or has been softened or removed.

### 4. Outline, then write

Write the outline first: title, the opening sentence that carries the conclusion, one line per section, and the visual each section uses. Then write the document to the [Structure](#structure) and [Visuals](#visuals) rules, in the format the destination renders ([DESTINATIONS.md](DESTINATIONS.md)). In Studio, call `get_writing_guide` before writing and follow it for blocks, saving, and checking.

Done when every section of the outline is written and every citation in the text resolves to an entry in the sources list.

### 5. Evaluate and fix

Run [Evaluate](#evaluate) on the draft, with the brief's objective as the declared objective. Fix what lost points, then evaluate again with a fresh evaluator. At most two fix passes; after that, stop and report what remains and why.

Done when the score is 10, or two fix passes are spent and each remaining lost point has a stated reason.

### 6. Deliver

Follow what the owner said about delivery, in the request or in standing instructions: review a preview first, or build/publish directly. If they said nothing, do not ask: create it in the destination's reversible form (a draft, or a local file) and give the link or path. A preview never publishes; publishing publicly always needs the owner's explicit word.

Hand over, short: the link or path, the final score with what keeps it below 10, the assumptions made, and anything left unchecked.

Done when the document exists in the chosen form and the owner has the handover.

## Structure

Every document has this core, scaled to its size. These are jobs, not mandatory headings: a short post can do the first three in its opening paragraph.

| Part | Job |
| --- | --- |
| Title | Says the subject and the point |
| Opening | The conclusion or main idea first, then the objective and who it is for |
| Scope | What it covers, and what the reader might expect but won't find |
| Body | One idea per section; headings that carry meaning, not labels |
| Evidence | Example, data, code, screenshot, or test result beside the claim it supports |
| Close | What to do or decide next; limits and open questions, only if they exist |
| Sources | Numbered, each cited inline where it is used |

A multi-page document adds a short summary at the top, a contents list, sections that can be read alone, appendices for detail that interrupts the argument, and a glossary only if terms need it.

Each document has one dominant kind; [KINDS.md](KINDS.md) gives what each kind adds or drops.

**Sources list** entries: number, title, publisher or author, link, access date. Repo files: path plus commit.

## Visuals

Choose by what the content is. A visual replaces or clarifies prose; a visual that only decorates gets cut.

| Content | Use |
| --- | --- |
| Several items compared on the same attributes | Table |
| Process, flow, architecture, relations | Diagram |
| Order matters | Numbered list |
| Quantities or trend | Chart |
| State or category | Short label or tag, carried by text and not only color |
| Warning or key takeaway | Callout |
| How something looks | Screenshot |
| Argument, cause, nuance | Prose |

- A paragraph carries one idea and stays around four lines. A longer one is a signal to split, tabulate, or cut.
- One diagram carries about a paragraph's worth of information. Write its caption first, then draw what the caption says.
- Every diagram, chart, and screenshot has alt text or a text equivalent.
- Diagram labels stay readable on a phone screen.
- Check what the destination renders before choosing a format ([DESTINATIONS.md](DESTINATIONS.md)).

## Evaluate

Score from 1 to 10 on five criteria, 0 to 2 points each, with the anchors, hard caps, and evaluator brief in [RUBRIC.md](RUBRIC.md).

1. **Get the document and its objective.** Read the whole document from its file, URL, paste, or Studio. Take the declared objective from the owner or, in Create mode, the brief; if none is given, infer it from the opening and say it was inferred. Done when you hold the full text and an objective.
2. **Dispatch a fresh evaluator.** Start a subagent with only the document, the objective, and the contents of [RUBRIC.md](RUBRIC.md), never the writing conversation, so the author does not grade itself. Without subagents, evaluate yourself with the same brief and say so in the output. Done when the evaluator returns the rubric's output.
3. **Check the result.** Every point lost or kept must rest on evidence quoted from the document; send back any criterion scored without a quote. Done when each criterion has a quote and a one-line reason.
4. **Report** in the rubric's output format. In Evaluate mode, stop here unless the owner asks for the fixes.

Never raise a score because a fix was attempted: fixed documents get a new evaluation.
