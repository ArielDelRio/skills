---
name: write-doc
description: "Write or evaluate a post or document to one quality bar, with every claim traceable. Use when the user wants a post, README, or write-up drafted from an idea, notes, or a conversation, wants an existing document scored or reviewed, or wants a writing profile for a project."
metadata:
  version: "1.2.0"
---

# Write doc

One quality bar for any post or document: **conclusion first**, no walls of text, no gaps, every checkable claim **traceable** to a source the author opened, and nothing invented on the owner's behalf. Slide decks are out of scope.

The skill has two layers:

- **Fixed core**, always applies: a clear objective, gaps closed or shown, claims supported, no walls of text, the owner's preview/direct choice, and the 1-10 rubric with its caps. It lives in this file and [RUBRIC.md](RUBRIC.md).
- **Profile**, varies by destination: reader, parts, length, language, how sources show, what renders, how it is delivered. Two built-in profiles work anywhere, [general](profiles/general.md) and [readme](profiles/readme.md); a project keeps its own in `docs/agents/write-doc.md`, pointed to from its `AGENTS.md`, with the fields and format in [PROFILE-MODE.md](PROFILE-MODE.md). A profile may **narrow** the core (gaps become open questions, a shorter length) but never **lower** it (unsourced claims, invented facts); ignore a line that lowers it, and say so.

Document **kind** (how-to, decision, report...) is a separate axis, in [KINDS.md](KINDS.md). The owner's **constraints** (length, tone, format, audience stated in the request) win over both the profile's and the kind's parts.

Write in the owner's language unless the profile says otherwise. A repo's own documentation standard wins over this skill's profiles; the fixed core still applies.

Three modes:

- **Create**: an idea, notes, or a conversation becomes a finished document. Follow [Create](#create).
- **Evaluate**: an existing document (file, URL, pasted text, a post in another tool) gets a score, the reasons, and proposed fixes. Follow [Evaluate](#evaluate). Evaluating is read-only: apply fixes only when the owner asks.
- **Profile** (`/write-doc profile` in Claude Code, `$write-doc profile` in Codex, or a request for a project's writing profile): create or update a project's profile file. Follow [PROFILE-MODE.md](PROFILE-MODE.md).

## Choose the profile

An **agent document** (an `AGENTS.md`, a `CLAUDE.md`, a skill, or a doc an agent reaches through a pointer in one of them) takes no profile: call the Skill tool with `writing-for-agents` (from `mattpocock/skills`) and follow it in place of this skill, in both Create and Evaluate. If it is not installed, tell the owner to install it and stop.

For any other document, a profile's **use** is its "When it applies" field. First match wins:

1. **What the owner names.** A named style with no profile: follow an example of that style in the repo if there is one; if not, use `general` with the nearest kind, say so, and offer to create the profile ([Suggest a profile](#suggest-a-profile)).
2. **The destination in the request** (a README, a post, a card), in this project or another. Match it against the project's profiles by use, then the built-in `readme` for a README (`general` is a fallback, never a match). For a destination in another project, take the first that exists: the writing guide or profile that destination's own tools provide; that project's `docs/agents/write-doc.md`, read only; `readme` for a README; `general`, saying no profile for the destination was found.
3. **The project configuration**: the profile whose use matches the document, else the default. "Default profile: none" goes on to step 4.
4. **The project itself**: repo name and remote, `AGENTS.md`, the docs already there, the tools the task uses. A tool merely being connected is not evidence.
5. `general`.

If a step leaves two profiles that would give clearly different documents, ask which one, with your recommendation. Say in one line which profile you used and why, so the owner can correct it. The profile's fields override the defaults in this file, and documents with the same use already in the repo set the shape within it (parts, frontmatter, where it goes).

### Suggest a profile

When you used a built-in profile in a repo with no `docs/agents/write-doc.md` and the repo evidently has documents of its own (a folder of posts, decision records, a house style), or the owner named a style with neither a profile nor an example, add one line to the handover offering to create one with the profile command for the harness in use. Offer it at most once per session; it never blocks the work.

## Create

### 1. Understand

Choose the profile. Read everything the owner gave, and look up every fact that can be looked up (repo files, docs, earlier messages) instead of asking for it. Extract the **brief**:

- Objective: what the reader knows, decides, or does after reading.
- Reader, and what they already know.
- Owner's constraints: length, tone, format, audience, as stated.
- Scope and non-scope.
- Key points and the evidence available.
- Destination, profile, and dominant kind ([KINDS.md](KINDS.md)).

Done when the profile is stated and every brief item has a value or is marked as a gap.

### 2. Close gaps

A **gap** is something only the owner can answer: a missing decision, an ambiguous statement, a contradiction, a claim about their own work. Ask only when a wrong guess would change the document's substance and there is no safe default. One round of at most three numbered questions, each with your recommended answer; never about destination or format when the profile has a default. Another round only when answers open new gaps.

An **assumption** is a choice with a safe, reversible default (tone, section order, a local draft); list each at handover. An owner-only gap that stays open (the owner is away, or an evaluation raises it later) becomes a question in the handover or a visible open question in the document. Never invent an owner, date, commitment, or byline, and never take a name from the environment as the author.

Done when every gap is answered, recorded as an assumption with a safe default, or shown as an open question.

### 3. Research and record sources

Prefer primary sources: official docs, source code, specs, the original study or dataset. Open each source and confirm it says what the claim says; a search snippet or a summary of the page is not confirmation. Record URL, title, publisher or author, and access date as you go. Repo files: path plus commit.

Sort every claim into one of three labels and keep them distinct in the text:

- **Sourced fact**: cited the way the profile's **Sources** field says.
- **Owner's experience or decision**: attributed as the owner stated it, with who and when only if they said.
- **Inference**: labelled as such ("this suggests", "likely").

When two sources disagree, prefer the more specific and more recent one, and mention the disagreement if the claim matters. A claim with no source found gets softened, removed, or stated as unverified. Never invent a source or cite one you did not open. Private sources and private information stay out of a public document; ask the owner when in doubt.

Done when every claim the profile's **Sources** field says needs a citation has an opened source or has been softened or removed.

### 4. Outline, then write

Write the outline first: title, the opening sentence that carries the conclusion, one line per part, and the visual each part uses. When the destination runs interactive blocks, plan them as [INTERACTIVE.md](INTERACTIVE.md) says. Then write within the owner's constraints and the profile's parts, length, and rendering rules, and the [Visuals](#visuals) rules.

Done when every part of the outline is written, the length fits the constraints, and every citation resolves.

### 5. Evaluate and fix

Run [Evaluate](#evaluate) on the draft. Before applying a fix, check the evaluator's factual claims (that a source says or doesn't say something, that a passage contradicts another); a fix that needs an owner-only answer follows step 2, never an invented one. At most two fix passes, each followed by a fresh evaluation; the last evaluation is the score you report.

Done when the score is 10, or two fix passes are spent and each remaining lost point has a stated reason.

### 6. Deliver

Follow what the owner said about delivery, in the request, standing instructions, or project configuration: review a preview first, or build/publish directly. If they said nothing, do not ask: create it in the profile's reversible form (where the project already keeps drafts, put it there) and give the link or path. A preview never publishes; publishing publicly always needs the owner's explicit word.

Hand over, short: the link or path, the profile and why, the final score with what keeps it below 10, the open questions for the owner, the assumptions made, anything left unchecked, and the profile offer when it applies.

Done when the document exists in the chosen form and the owner has the handover.

## Visuals

Choose by what the content is. A visual replaces or clarifies prose; a visual that only decorates gets cut. The profile says which of these render at its destination and how.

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
- Every diagram, chart, and screenshot has alt text or a text equivalent, with labels readable on a phone screen.

## Evaluate

Score from 1 to 10 on five criteria, 0 to 2 points each, with the anchors, hard caps, and evaluator brief in [RUBRIC.md](RUBRIC.md).

1. **Get the inputs.** Read the whole document from its file, URL, paste, or the tool that holds it. Take the declared objective and the owner's constraints from the owner or, in Create mode, the brief; if no objective is given, infer it from the opening and say so. Choose the profile as in [Choose the profile](#choose-the-profile), and note the destination. Done when you hold the full text, objective, constraints, destination, and profile.
2. **Dispatch a fresh evaluator.** Start a subagent with only the document, objective, constraints, destination, the profile (with any standard or profile its fields point to), [KINDS.md](KINDS.md), and [RUBRIC.md](RUBRIC.md), as contents or readable paths; never the writing conversation, so the author does not grade itself. Without subagents, evaluate yourself with the same brief and say so. Done when the evaluator returns the rubric's output.
3. **Check the result.** Every point lost or kept rests on evidence quoted from the document; send back any criterion scored without a quote. Done when each criterion has a quote and a one-line reason.
4. **Report** in the rubric's output format, naming the profile. In Evaluate mode, stop here unless the owner asks for the fixes.

Never raise a score because a fix was attempted: fixed documents get a new evaluation.
