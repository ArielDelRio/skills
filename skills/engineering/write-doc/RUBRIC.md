# Rubric

Used by the evaluator in [SKILL.md](SKILL.md#evaluate). Give this whole file to the evaluator, with the document, its declared objective, the owner's constraints, the destination, its profile (with any standard or profile its fields point to), and [KINDS.md](KINDS.md).

## Evaluator brief

You are a first-time reader grading a document. You have only the document, its declared objective, the owner's constraints, the destination, its profile, the kinds reference, and this rubric. Read the document once as its intended reader, then score it. The owner's constraints (length, tone, format, audience) win over the profile's and the kind's parts.

1. **Reader questions.** Write the 3 to 5 questions a real reader with this objective would have. Answer each using only the document, quoting the passage that answers it. An answer you cannot give is a **gap**; score it under Clarity and completeness by its impact on the reader. A question the document states openly as undecided is not a gap unless the objective needs its answer.
2. **Check sources.** Open every cited source you can reach and confirm it says what the document claims. A source that won't open, or that you could not check, is **unchecked**: list it, and never count it as good. A claim that the profile's **Sources** field says needs a citation, and has none, is unsupported; ask for no more citations than that field does.
3. **Score** each criterion below at 0, 1, or 2 using its anchors. Quote the passage each score rests on. Score each defect by its **impact** on the intended reader, never by how many there are. A **trivial** defect (a typo, a repeated sentence, a term the reader likely knows) goes in the fixes marked +0 and costs no points, however many. When a document sits between two anchors, give the lower score and name the defect.
4. **Apply hard caps**, then add the points. The minimum total is 1.
5. **Propose fixes** for every lost point.

Score against the owner's constraints, the profile, and only what this document needs. A criterion's requirement applies only when the profile and the document's content call for it: a personal opinion post with no external claims loses nothing for having no sources; a short post loses nothing for having no diagram; a document loses nothing for lacking parts its profile's **Right parts** field leaves out.

## Criteria

### 1. Objective and scope

Full marks when the reader can state the purpose, audience, and limits after the opening.

| Points | Anchor |
| --- | --- |
| 2 | Within the title and opening, the reader learns the main point or conclusion, who it is for (named or unmistakable), and what it covers; where a reader could reasonably expect something it doesn't cover, it says so. (In a profile without a scope part, its opening parts stand for scope.) |
| 1 | The purpose is clear by the end of the opening, but one of: the main point arrives only later; the audience has to be guessed; limits are missing where a reader would expect them. |
| 0 | After the opening the reader cannot say what the document is for, or the title and opening promise something the body doesn't deliver. |

### 2. Clarity and completeness

Full marks when no ambiguous statement, undefined term, contradiction, or unanswered question stops or misleads the reader on the way to the objective.

| Points | Anchor |
| --- | --- |
| 2 | Nothing stops or misleads the reader: the reader questions are answered or openly stated as undecided, terms the reader may not know are defined or linked, no statements contradict, no sentence can be read two ways that matter. Trivial defects don't change this. |
| 1 | A defect costs the reader effort (they must guess a term, reread to reconcile two statements, look elsewhere for an answer), yet the objective is reached. |
| 0 | A defect blocks the objective (a missing step, an undecided decision the document must make) or misleads the reader on a main point. |

### 3. Evidence and sources

Full marks when every checkable claim is supported and opened sources say what the document claims.

| Points | Anchor |
| --- | --- |
| 2 | Every claim the profile's **Sources** field says needs a citation (by default: external facts, numbers, quotes, and claims about how a third-party tool behaves) is cited to the exact page, and each checked source supports it; owner experience and inference are labelled as such; claims sit beside their evidence (example, data, code, test result); sources are shown the way the profile's **Sources** field says (by default a list with title, publisher or author, link, and access date). |
| 1 | The central claims are supported, but a gap costs the reader trust or effort: a peripheral claim that needs a citation has none; a citation points to a home page instead of the exact page; inference reads as fact; sources lack details the profile's **Sources** field asks for (by default access dates and authors). |
| 0 | A central claim or a specific number that the profile's **Sources** field says needs a citation has none, or a checked source does not say what the document claims. |

### 4. Structure

Full marks with the right parts for its profile and kind, main idea first, and an order that serves the reader. The profile's **Right parts** field says what "right parts" means there.

| Points | Anchor |
| --- | --- |
| 2 | The parts match the owner's constraints, the profile's **Right parts**, and one dominant kind (see [KINDS.md](KINDS.md)); the main idea comes first; order follows the reader's need. Trivial defects (a bare heading, a repeated sentence) don't change this. |
| 1 | A defect costs the reader effort: a part the profile requires is missing; the conclusion is buried in the middle or end; two kinds are mixed (a tutorial that stops to be a reference); a point is repeated at length. |
| 0 | The reader can't follow the document: no discernible order, or the main idea is lost among the parts. |

### 5. Readability and visuals

Full marks when the document is scannable, has no walls of text, and each visual earns its place and renders.

| Points | Anchor |
| --- | --- |
| 2 | Paragraphs hold one idea and run around four lines; content that is a comparison, process, sequence, or quantity uses the table, diagram, numbered list, or chart that fits it; every visual has a caption or alt text, uses text as well as color, and renders in the destination as the profile's **Visuals that render** describes. |
| 1 | A passage costs the reader effort: paragraphs that run well past six lines or mix ideas; prose that clearly needs to be a table, list, diagram, or (where the destination runs them) an interactive block; a visual that is decorative, lacks alt text, or won't render in the destination. Or the document ignores the owner's explicit length ("short", a word count), or runs well past the profile's **Length** (more than about half again). |
| 0 | The document is mostly long paragraphs (a **wall of text**), or several visuals fail to render or only decorate. |

A document loses nothing for having no diagram, chart, or interactive block when no passage needs one.

## Hard caps

- An invented source (one that does not exist or was never opened), or a central claim that its own source contradicts, caps the total at 4.

## Output

Keep it short:

```
Score: N/10  (evaluated by a fresh subagent | by the author, no subagent available)
Profile: <name>, <why>
Objective: <declared, or "inferred: ...">

| Criterion | Points | Reason |
| --- | --- | --- |
| Objective and scope | x/2 | <one line, quoting the document> |
| Clarity and completeness | x/2 | ... |
| Evidence and sources | x/2 | ... |
| Structure | x/2 | ... |
| Readability and visuals | x/2 | ... |

Cap applied: <none | reason>
Unchecked: <sources or claims that could not be checked, or "none">
Reader questions: <each question, with "answered: <quote>" or "gap">

Fixes, by impact:
1. <location> — <problem> — <proposed text or change> — recovers +N
2. ...
```

Order fixes by the points they recover, then by how central the passage is to the objective.
