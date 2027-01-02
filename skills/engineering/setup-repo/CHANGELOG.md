# Changelog

## 0.12.0

Fixes from a `setup-repo check` run on a repo set up with 0.10.0:

- `testing` standard: three to five journeys hold when component tests cover each screen; without that level, the main path of each screen is a journey too.
- Verification section of the block: a script that fixes what a check reports goes in parentheses on that check, and a repo with a `Dockerfile` gets a bullet that builds the image when it or the dependencies change.
- `modules` standard: the Layers table has a row for routes or pages in the layout the framework requires.
- `documentation` and `software-design-philosophy` templates are written as a Markdown formatter leaves them (`·` without spaces, `_italic_`), so a re-run shows no formatting diff.

## 0.11.0

- Renamed from `setup-ariel-skills` to `setup-repo`, following the repo's verb-object naming. Markers and stamps now say `setup-repo`; a run on a repo with the legacy `setup-ariel-skills` markers or stamps rewrites them. Invoke it as `/setup-repo` (Claude Code) or `$setup-repo` (Codex).
- Step 0 consolidates and audits the agent files itself, with the audit rules in `AUDIT.md`. The import-only `CLAUDE.md` exception for Claude Code before v2.1.281 is dropped.
- Fixes from an end-to-end evaluation on three repos (a new one, an upgrade from 0.7.1, and local edits with a re-run):
  - Local edits inside the managed block are shown in the draft to keep or drop, instead of being replaced by the template.
  - Equivalent sections outside the block are adopted with or without markers, and a missing `AGENTS.md` is created.
  - Verification accepts skills skipped in Section B instead of requiring them in `skills-lock.json`.
  - Every managed file gets this version's stamp, even when left as it is. The `aligned-with` stamp comes from the template and only the drift review moves it.
  - Comparison with a template ignores formatting and the `modules.md` Layers table, so a re-run on an unchanged repo shows no diff.
  - On an upgrade, the findings summarise the changelog entries since the installed version.
  - User-level skills are read from the user's skill folders and plugins, not from the project the session started in.
  - `RECOMMENDATIONS.md` names `CODING_STANDARDS.md` where it still said `README.md`.

## 0.10.2

- Move the `aligned-with` stamp of the software design philosophy template to wondelai/skills `36ce075`. The upstream changes touch nothing in the skill's folder, so the standard needs no edits.

## 0.10.1

- Step 0 now deletes `CLAUDE.md` instead of reducing it to `@AGENTS.md`, since Claude Code reads `AGENTS.md` natively and a `CLAUDE.md` shadows it.

## 0.10.0

- `modules` standard: exports are checked, not only promised. Verification adds an unused-exports check over `index.ts` and `lib/`, with files loaded outside the import graph declared in its config.
- New toolchain offer under `modules`: `knip`, run by the lint script.
- `software-design-philosophy` standard: the review signals add three of the book's red flags: overexposure, pass-through methods, and comments that repeat the code.

## 0.9.0

- New `documentation` standard in `core`: the README as the project's interface (what it does as a sentence and a capabilities table, install, quickstart, interface map, guides, update), the four Diátaxis kinds and where each lives, a fixed reference format per entry type (function, config, hook, endpoint, CLI, environment variable, error code), writing rules for developers and agents, and a section for published packages (`docs/` shipped in the tarball).

## 0.8.1

- Move the `aligned-with` stamps of the testing, software design philosophy and clean architecture templates to the latest upstream commits. The upstream changes (a `tdd` anti-pattern, a corrected outbox example, nothing in the design skill's folder) needed no edits to the standards.

## 0.8.0

- New `modules` recommendation and standard: each module is a folder with an `index.ts` as its interface and a private `lib/`, grouped in layers (server, API client, reusable UI, features), with limits on function length, complexity and parameters.
- Toolchain offer that enforces it: a Biome fragment (`templates/biome-modules.jsonc`) or the equivalent ESLint rules.

## 0.7.2

- Workflow readiness: "Improve" is ready only with pre-commit hooks or CI; a linter alone is partial.

## 0.7.1

Fixes from the second end-to-end run (Home Hub, 0.6.0 to 0.7.0):

- The draft is its own message with full files and diffs, written before the confirmation question.
- Row order is not a change: existing rows stay, new rows are appended. The Testing row moves last in the template.
- Exploration checks the language of `README.md`, `docs/`, and comments, and the draft proposes exceptions for differences.

## 0.7.0

Fixes from the first end-to-end run (Home Hub, 0.5.0 to 0.6.0):

- The draft must show new files in full and changes as diffs; a summary is not a draft.
- Sections are asked one at a time, and step 0 approvals finish before exploration instead of being batched with setup questions.
- Every standard gets an **Adoption in this repo** section, not only architecture standards.
- Ask before installing dependencies needed by verification commands.
- The Language section records intentional exceptions (such as a user-facing README in another language).
- Step 0: guidance on maintaining the instruction file is not a no-op, and pointers to non-obvious files are navigation, not a cache.

## 0.6.0

- "Profiles" are now called **recommendations** (`RECOMMENDATIONS.md`).
- New `testing` standard, always recommended and aligned with Matt's `tdd`: test levels, critical-journey selection for end-to-end tests, mutation testing as a suite-quality signal, and when each specialized test type pays off.
- New recommendations: `testing`, `mutation` (StrykerJS, mutmut, cargo-mutants, Gremlins, PIT; report-only on changed code), `property-based`.
- `playwright` adds a journey review that lists critical journeys and which are covered.
- Research behind it: `docs/research/testing-strategies.md`.

## 0.5.0

- Adopt equivalent unmarked sections in `AGENTS.md` (language, standards, verification, testing) into the managed block instead of appending a duplicate.

## 0.4.0

- `architecture` is always recommended; every profile, `core` included, is a recommendation the user can decline.
- Standards record the upstream commit of their supporting skill (`aligned-with` stamp) and a precedence table of where they override it.
- New `scripts/check-drift.sh`; verification reports drifted standards and proposes updates.

## 0.3.0

- Run Matt Pocock's setup inside this run (reading his user-invoked `SKILL.md`), writing its block into `AGENTS.md`; offer to install his skills at user level when missing.
- Check readiness of each step of his workflow: grill, plan, build, review, ship, improve.
- Standards index moves from `docs/standards/README.md` to root `CODING_STANDARDS.md`, which `code-review` reads and `retro` extends. Existing indexes are proposed for merge.
- Templates name skills instead of linking `.agents/skills/` paths, which break when a skill is installed at user level.

## 0.2.0

- New step 0: consolidate the agent files first, so `AGENTS.md` is the single instruction file and `CLAUDE.md` only imports it. The managed block always goes into `AGENTS.md`.
- Recommend running `setup-matt-pocock-skills` before this skill, and re-running step 0 if it ran after.
- Skip profile skills that already reach the agent from a user-level install or plugin, to avoid duplicates.
- `core` adds `writing-for-agents` from `mattpocock/skills`.

## 0.1.0

- Initial version: profiles `core`, `architecture`, `typescript`, `web-ui`, `react`, `workers`, `vitest`, `playwright`; managed block in `AGENTS.md` / `CLAUDE.md`; standards for Clean Architecture and software design philosophy.
