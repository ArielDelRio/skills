# Changelog

## 1.2.0

- Agent documents (`AGENTS.md`, `CLAUDE.md`, skills) route to `writing-for-agents` instead of a `write-doc` profile, in Create and Evaluate.

## 1.1.0

- Profile files: the example drops the `Other kinds` line (profiles match by "When it applies"), allows `Default profile: none`, and the Sources field says what needs a citation. Profile mode updates unstamped, older, or differently shaped files without rewriting them.
- Rubric scores defects by impact on the reader instead of by count; the owner's constraints and the destination reach the evaluator.
- Profile choice: a profile's use is its "When it applies"; documents with the same use already in the repo shape the output; a named style with no profile follows a repo example or the nearest kind.
- Create asks at most three questions, never invents an owner's decision, and keeps the owner's length and tone over the profile's parts.

## 1.0.0

- First release: Create, Evaluate, and Profile modes; built-in `general` and `readme` profiles; project profiles in `docs/agents/write-doc.md`, stamped with the skill version.
