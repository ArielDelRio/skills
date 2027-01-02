---
name: write-doc
description: "Write or evaluate a post or document to one quality bar, with every claim traceable. Use when the user wants a post, README, or write-up drafted from an idea, notes, or a conversation, wants an existing document scored or reviewed, or wants a writing profile for a project."
metadata:
  version: "1.0.0"
---

# Write doc

One quality bar for any post or document: **conclusion first**, no walls of text, no gaps, every checkable claim **traceable** to a source the author opened. Slide decks are out of scope.

The skill has two layers:

- **Fixed core**, always applies: a clear objective, gaps closed, claims supported, no walls of text, the owner's preview/direct choice, and the 1-10 rubric with its caps. It lives in this file and [RUBRIC.md](RUBRIC.md).
- **Profile**, varies by destination: reader, parts, length, language, how sources show, what renders, how it is delivered. The skill ships two built-in profiles that work anywhere, [general](profiles/general.md) and [readme](profiles/readme.md); a profile tied to one project lives in that project's repo ([Project profiles](#project-profiles)). A profile may narrow the core; it never lowers it.

Document **kind** (how-to, decision, report...) is a separate axis, in [KINDS.md](KINDS.md); a profile can narrow which kinds fit.

Write in the owner's language (the one they write to you in) unless the profile says otherwise. A repo's own documentation standard wins over this skill's profiles where they conflict; the fixed core still applies.

Three modes:

- **Create**: an idea, notes, or a conversation becomes a finished document. Follow [Create](#create).
- **Evaluate**: an existing document (file, URL, pasted text, a post in another tool) gets a score, the reasons, and proposed fixes. Follow [Evaluate](#evaluate). Evaluating is read-only: apply fixes only when the owner asks.
- **Profile** (`/write-doc profile`, or a request for a project's writing profile): create or update a project's profile file. Follow [PROFILE-MODE.md](PROFILE-MODE.md).

## Choose the profile

First match wins:

1. The profile or style the owner names. It always wins, including over the project configuration.
2. The destination evident in the request. A README file uses the project's README profile if it defines one, else the built-in `readme`. A destination that belongs to another project follows [Writing for another project](#writing-for-another-project).
3. The project configuration, `docs/agents/write-doc.md`: the profile it assigns to this kind of document, else its default.
4. With no configuration, identify the destination from the project and where you are running: repo name and remote, `AGENTS.md`, the docs already there, the connected tools the task itself uses. A tool merely being connected is not evidence. If the destination belongs to another project, follow [Writing for another project](#writing-for-another-project).
5. `general`.

If step 4 leaves two profiles that would give clearly different documents, ask which one, with your recommendation.

Say in one line which profile you used and why, so the owner can correct it. Then read the profile; its fields override the defaults in this file.

## Project profiles

A project keeps its own profiles in `docs/agents/write-doc.md`, pointed to from its `AGENTS.md` (for example: "Posts and documents: see `docs/agents/write-doc.md`."). The file holds one or more full profiles with the same fields as the built-in ones, says which is the default, and which kinds of document use another. It cannot lower the fixed core or the rubric's caps; ignore any line that tries, and say so. [PROFILE-MODE.md](PROFILE-MODE.md) has the format and creates the file.

### Writing for another project

When the destination belongs to a project other than the one you are in (a post for an app while working in another repo), take the first that exists:

1. The writing guide or profile the destination's own tools provide; follow it for blocks, saving, and checking.
2. That project's `docs/agents/write-doc.md`, if its checkout is readable. Read it only; that repo stays unchanged.
3. `general`, saying that no profile for the destination was found.

### Suggest a profile

When you used a built-in profile in a repo with no `docs/agents/write-doc.md`, and the repo evidently has its own kind of document (a folder of posts, decision records, a house style), add one line to the handover offering to create a profile with `/write-doc profile`. Offer it at most once per session, and only when the owner didn't name the profile. The offer never blocks the work.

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

A **gap** is something only the owner can answer that would change the document: a missing decision, an ambiguous statement, a contradiction, an unsupported claim about their own work. Ask one short numbered round, each question with your recommended answer, so the owner can reply "ok" or correct one line. Ask another round only when the answers open new gaps. With no gaps, ask nothing.

If the owner is not available or says to go ahead, take your recommended answers as **assumptions** and list them when handing over.

Done when every gap is answered or recorded as an assumption.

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

Done when every part of the outline is written and every citation resolves, in the form the profile's **Sources** field gives.

### 5. Evaluate and fix

Run [Evaluate](#evaluate) on the draft, with the brief's objective and the chosen profile. Fix what lost points, then evaluate again with a fresh evaluator. At most two fix passes; after that, stop and report what remains and why.

Done when the score is 10, or two fix passes are spent and each remaining lost point has a stated reason.

### 6. Deliver

Follow what the owner said about delivery, in the request, standing instructions, or project configuration: review a preview first, or build/publish directly. If they said nothing, do not ask: create it in the profile's reversible form (where the project already keeps drafts, put it there) and give the link or path. A preview never publishes; publishing publicly always needs the owner's explicit word.

Hand over, short: the link or path, the profile and why, the final score with what keeps it below 10, the assumptions made, anything left unchecked, and the profile offer from [Suggest a profile](#suggest-a-profile) when it applies.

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

### Interactive blocks

When the profile says the destination runs interactive blocks (live code, embeds), go through the outline section by section in Create step 4 and ask what the reader would understand better by **trying**, **moving**, or **seeing** it than by reading: a playground, a before/after comparison, a slider or simulation, a step-through diagram, a chart, a quiz, 3D or canvas, an embedded demo. Write each chosen block into the outline beside its section, with one line on what it teaches. Prose stays where it is the best form.

- Each block teaches something the text just said: a sentence before it says what to do in it, and one after it says what to notice.
- The text carries the main point on its own, so the document still works when a block can't run.
- Few strong blocks beat many. A document with nothing worth a block is complete without one; a block that only decorates gets cut.
- How to build and check blocks comes from the destination's own guide or profile.

## Evaluate

Score from 1 to 10 on five criteria, 0 to 2 points each, with the anchors, hard caps, and evaluator brief in [RUBRIC.md](RUBRIC.md).

1. **Get the document, objective, and profile.** Read the whole document from its file, URL, paste, or the tool that holds it. Take the declared objective from the owner or, in Create mode, the brief; if none is given, infer it from the opening and say it was inferred. Choose the profile as in [Choose the profile](#choose-the-profile). Done when you hold the full text, an objective, and a profile.
2. **Dispatch a fresh evaluator.** Start a subagent with only the document, the objective, the profile (with any standard or profile its fields point to), [KINDS.md](KINDS.md), and [RUBRIC.md](RUBRIC.md), never the writing conversation, so the author does not grade itself. Without subagents, evaluate yourself with the same brief and say so in the output. Done when the evaluator returns the rubric's output.
3. **Check the result.** Every point lost or kept must rest on evidence quoted from the document; send back any criterion scored without a quote. Done when each criterion has a quote and a one-line reason.
4. **Report** in the rubric's output format, naming the profile. In Evaluate mode, stop here unless the owner asks for the fixes.

Never raise a score because a fix was attempted: fixed documents get a new evaluation.
