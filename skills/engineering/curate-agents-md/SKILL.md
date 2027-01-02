---
name: curate-agents-md
description: "Consolidate and audit a repo's agent instruction files so AGENTS.md is the single source and no CLAUDE.md shadows it. Use when the user wants to review, clean up, consolidate, or shorten AGENTS.md or CLAUDE.md, when the two disagree, or before another skill writes into them."
---

# Curate AGENTS.md

Make `AGENTS.md` the one **source of truth** for agent instructions in this repo, then audit it so it stays short and made of **pointers**: lines that name where material lives and the condition for reading it.

Codex and Claude Code (v2.1.277+) both read `AGENTS.md` natively. Claude Code **shadows** it: when a `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` exists in the working directory or above, it reads only the `CLAUDE.md` files, and a subdirectory's `CLAUDE.md` likewise hides that subdirectory's `AGENTS.md`. So the target is a repo with no `CLAUDE.md` at all ([docs](https://code.claude.com/docs/en/memory#agents-md)).

Before drafting any change, call the Skill tool with `writing-for-agents`. It defines pointers, the two loads, caches, no-ops, and sediment; the audit below applies those terms. If that skill is unavailable, say so and continue with the rules in [AUDIT.md](./AUDIT.md).

Present a report and a diff, then write only what the user approves.

## Process

### 1. Inventory

Find every instruction file in the repo, excluding `node_modules/`, `.git/`, and installed skill folders (`.agents/skills/`, `.claude/skills/`):

```bash
find . \( -name AGENTS.md -o -name CLAUDE.md -o -name CLAUDE.local.md \) -not -path '*/node_modules/*' -not -path './.git/*' -not -path '*/.agents/skills/*' -not -path '*/.claude/skills/*'
```

For each `CLAUDE.md` (including `.claude/CLAUDE.md`), classify it as: **import-only** (just `@AGENTS.md`, optionally with a heading), **symlink** to the sibling `AGENTS.md`, or **standalone** content.

`CLAUDE.local.md` is personal: leave its content alone, but report that it shadows `AGENTS.md` for its owner. Offer two fixes: move its content to `~/.claude/CLAUDE.md` (which never shadows), or set `/config` → "Project instructions" to `claude-md-and-agents-md` so both load.

Note the **managed blocks** written by other skills. Each one stays exactly as written and is moved as a single unit:

- `## Agent skills` with `### Issue tracker` / `### Triage labels` / `### Domain docs` subsections: owned by `setup-matt-pocock-skills`.
- Content between `<!-- setup-repo:start ... -->` and `<!-- setup-repo:end -->` (or the legacy `setup-ariel-skills` markers): owned by `setup-repo`.

The completion criterion: every instruction file is listed with its classification and its managed blocks.

### 2. Consolidate

For each directory that has a `CLAUDE.md`:

- Move every instruction that is only in `CLAUDE.md` into the sibling `AGENTS.md` (create it if missing), including managed blocks.
- Where the two files say different things about the same topic (commands, language, conventions, workflow), list each contradiction with both versions quoted and ask the user which one wins. Do not choose for them.
- Instructions that only apply to Claude Code (for example, a tool name that only Claude Code has) stay in `AGENTS.md` under a short note naming the harness, so Codex reads them as not applying.

Then delete the `CLAUDE.md`, whether standalone, import-only, or a symlink. Keep an import-only `CLAUDE.md` (exactly `@AGENTS.md`) only when the user says someone still runs Claude Code older than v2.1.281, which in some sessions reads `CLAUDE.md` only.

The completion criterion: every instruction from every `CLAUDE.md` is either placed in `AGENTS.md` or resolved by the user as dropped, and every `CLAUDE.md` is marked for deletion or kept as import-only by the user's choice.

### 3. Audit

Audit each `AGENTS.md` with the rules in [AUDIT.md](./AUDIT.md). The completion criterion: every rule has been checked against every line, and every finding names the line, the rule, and the proposed change.

Verify against the repo rather than from memory: run `ls`/`test -e` on every path, look up every command in `package.json` scripts or the equivalent, and compare each section against `README.md`, `CONTRIBUTING.md`, and `docs/` for duplicated material.

### 4. Report and confirm

Show the user:

1. **Consolidation**: files merged, contradictions with the user's decisions, `CLAUDE.md` files to delete, and any `CLAUDE.local.md` that shadows `AGENTS.md`.
2. **Findings**: grouped by rule, most consequential first (broken paths and contradictions before style).
3. **Diff**: the proposed `AGENTS.md`, plus any material moved into a linked doc (new file path and contents).
4. **Size**: line count before and after.

Let the user accept, reject, or edit each change. Nothing is written until they confirm.

### 5. Write and verify

Apply the approved changes. Then check:

- No `CLAUDE.md` remains in scope, except import-only ones the user chose to keep.
- Every relative link and path in each `AGENTS.md` resolves.
- Managed blocks are intact, character for character, apart from their new location.
- `git status` shows only the files the user approved.

Report the result in a few lines.
