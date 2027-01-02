---
name: write-doc
description: "Write or evaluate a post or document to one quality bar, with every claim traceable. Use when the user wants a post, README, or idea card drafted from an idea, notes, or a conversation, or wants an existing document scored or reviewed."
---

# Write doc

One quality bar for any post or document: **conclusion first**, no walls of text, no gaps, every checkable claim **traceable** to a source the author opened. Slide decks are out of scope.

The skill has two layers:

- **Fixed core**, always applies: a clear objective, gaps closed, claims supported, no walls of text, the owner's preview/direct choice, and the 1-10 rubric with its caps. It lives in this file and [RUBRIC.md](RUBRIC.md).
- **Profile**, varies by destination: reader, parts, length, language, how sources show, what renders, how it is delivered. One file per profile in [profiles/](profiles/). A profile may narrow the core; it never lowers it.

Document **kind** (how-to, decision, report...) is a separate axis, in [KINDS.md](KINDS.md); a profile can narrow which kinds fit.

Write in the owner's language (the one they write to you in) unless the profile or the project says otherwise. A repo's own documentation standard wins over this skill where they conflict.

Two modes:

- **Create**: an idea, notes, or a conversation becomes a finished document. Follow [Create](#create).
- **Evaluate**: an existing document (file, URL, pasted text, Studio post, sift card) gets a score, the reasons, and proposed fixes. Follow [Evaluate](#evaluate). Evaluating is read-only: apply fixes only when the owner asks.

## Choose the profile

First match wins:

1. The profile or style the owner names. It always wins, including over the project configuration.
2. The destination evident in the request: a README file → `readme`; a Studio post → `studio-post`; a sift card → `sift-idea`. "Write the README" in a repo whose configuration defaults to `studio-post` still uses `readme`.
3. The project's configuration, `docs/agents/write-doc.md` ([format](#project-configuration)).
4. With no configuration, identify it from the project and where you are running: repo name and remote, `AGENTS.md`, the docs already there, the connected tools the task itself uses. A Studio or sift tool merely being connected is not evidence.
5. `general`.

If step 4 leaves two profiles that would give clearly different documents, ask which one, with your recommendation.

| Profile | For |
| --- | --- |
| [studio-post](profiles/studio-post.md) | A post in Studio |
| [sift-idea](profiles/sift-idea.md) | An idea or proposal as a sift card |
| [readme](profiles/readme.md) | A repo or npm package README |
| [general](profiles/general.md) | Anything else; the default structure |

Say in one line which profile you used and why. Then read the profile file; its fields override the defaults in this file.

## Project configuration

A project can set defaults in `docs/agents/write-doc.md`, pointed to from its `AGENTS.md` (for example: "Posts and documents: see `docs/agents/write-doc.md`."). It names the default profile and where documents go, can change a profile's parts, length, language, or default delivery, and can define a profile of its own with the same fields as the files in [profiles/](profiles/). It cannot lower the fixed core or the rubric's caps; ignore any line that tries, and say so.

```markdown
# write-doc

- Default profile: studio-post
- Documents go to: Studio, project "Platform notes"
- Language: Spanish
- Delivery: preview first

## Profile: incident-report

- When it applies: postmortems after a production incident
- Reader: engineers and support leads
- Parts, in order: summary (required), timeline table (required), cause (required), fixes with owners (required), open questions (optional)
- Length: one page
- Everything else: as `general`
```

## Create

### 1. Understand

Choose the profile. Read everything the owner gave, and look up every fact that can be looked up (repo files, docs, earlier messages) instead of asking for it. Extract the **brief**:

- Objective: what the reader knows, decides, or does after reading.
- Reader, and what they already know.
- Scope and non-scope.
- Key points.
- Evidence available.
- Destination and profile.
- Dominant kind, from [KINDS.md](KINDS.md).

Done when the profile is stated and every brief item has a value or is marked as a gap.

### 2. Close gaps

A **gap** is something only the owner can answer that would change the document: a missing decision, an ambiguous statement, a contradiction, an unsupported claim about their own work. Ask one short numbered round, each question with your recommended answer, so the owner can reply "ok" or correct one line. Ask another round only when the answers open new gaps and the profile allows it. With no gaps, ask nothing.

If the owner is not available or says to go ahead, take your recommended answers as **assumptions** and list them when handing over.

Done when every gap is answered, recorded as an assumption, or (where the profile says so) turned into an open question in the document.

### 3. Research and record sources

Prefer primary sources: official docs, source code, specs, the original study or dataset. Open each source and confirm it says what the claim says; a search snippet or a summary of the page is not confirmation. Record URL, title, publisher or author, and access date as you go. Repo files: path plus commit.

Sort every claim into one of three labels and keep them distinct in the text:

- **Sourced fact**: cited to the exact page, shown the way the profile says.
- **Owner's experience or decision**: attributed by name and date, for example "Ariel's decision, 2027-01-01".
- **Inference**: labelled as such ("this suggests", "likely").

When two sources disagree, prefer the more specific and more recent one, and mention the disagreement if the claim matters to the objective. A claim with no source found gets softened, removed, or stated as unverified. Never invent a source or cite one you did not open. Private sources and private information stay out of a public document; ask the owner when in doubt.

Done when every external fact, number, quote, and claim about how a third-party tool behaves has an opened source or has been softened or removed.

### 4. Outline, then write

Write the outline first: title, the opening sentence that carries the conclusion, one line per part, and the visual each part uses. Then write the document with the profile's parts, length, and rendering rules, and the [Visuals](#visuals) rules.

Done when every part of the outline is written and every citation resolves to an entry in the sources list.

### 5. Evaluate and fix

Run [Evaluate](#evaluate) on the draft, with the brief's objective and the chosen profile. Fix what lost points, then evaluate again with a fresh evaluator. At most two fix passes; after that, stop and report what remains and why.

Done when the score is 10, or two fix passes are spent and each remaining lost point has a stated reason.

### 6. Deliver

Follow what the owner said about delivery, in the request, standing instructions, project configuration, or the project's own conventions (for example drafts kept as files in the repo): review a preview first, or build/publish directly. If they said nothing, do not ask: create it in the profile's reversible form and give the link or path. A preview never publishes; publishing publicly always needs the owner's explicit word.

Hand over, short: the link or path, the profile and why, the final score with what keeps it below 10, the assumptions made, and anything left unchecked.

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
- Every diagram, chart, and screenshot has alt text or a text equivalent.
- Diagram labels stay readable on a phone screen.

## Evaluate

Score from 1 to 10 on five criteria, 0 to 2 points each, with the anchors, hard caps, and evaluator brief in [RUBRIC.md](RUBRIC.md).

1. **Get the document, objective, and profile.** Read the whole document from its file, URL, paste, Studio, or sift. Take the declared objective from the owner or, in Create mode, the brief; if none is given, infer it from the opening and say it was inferred. Choose the profile as in [Choose the profile](#choose-the-profile). Done when you hold the full text, an objective, and a profile.
2. **Dispatch a fresh evaluator.** Start a subagent with only the document, the objective, the profile file (plus any project override), [KINDS.md](KINDS.md), and [RUBRIC.md](RUBRIC.md), never the writing conversation, so the author does not grade itself. Without subagents, evaluate yourself with the same brief and say so in the output. Done when the evaluator returns the rubric's output.
3. **Check the result.** Every point lost or kept must rest on evidence quoted from the document; send back any criterion scored without a quote. Done when each criterion has a quote and a one-line reason.
4. **Report** in the rubric's output format, naming the profile. In Evaluate mode, stop here unless the owner asks for the fixes.

Never raise a score because a fix was attempted: fixed documents get a new evaluation.
