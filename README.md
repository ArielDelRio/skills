<h1 align="center">
  <img src="docs/images/banner.png" alt="Ariel's skills" width="640">
</h1>

My agent skills for Claude Code and Codex, plus a setup skill that prepares any repo with my engineering standards and the third-party skills that fit its stack.

## Install

All skills:

```bash
npx skills@latest add ArielDelRio/skills -a claude-code codex
```

One skill:

```bash
npx skills@latest add ArielDelRio/skills -a claude-code codex -s setup-pwa
```

Add `-g` to install for your user instead of the current project. List the skills with `--list`. Update later with `npx skills@latest update`.

## Set up a repo

In the repo, run `/setup-ariel-skills` (Claude Code) or `$setup-ariel-skills` (Codex). It:

1. Runs `curate-agents-md`, so `AGENTS.md` is the single instruction file and no `CLAUDE.md` shadows it.
2. Detects the stack and proposes **recommendations** per stack (`core`, `architecture`, `modules`, `testing`, `typescript`, `web-ui`, `react`, `workers`, `vitest`, `playwright`, `mutation`, `property-based`), each one optional.
3. Shows a draft of everything it will write and waits for your confirmation.
4. Writes a managed block into `AGENTS.md`, writes `CODING_STANDARDS.md` with the applicable standards in `docs/standards/`, and installs the recommended skills at project level, recorded in `skills-lock.json`.
5. Sets up [Matt Pocock's workflow](./skills/engineering/setup-ariel-skills/MATT-WORKFLOW.md) (grill, implement, code-review, pr, retro): offers to install his skills, runs his setup here, and writes its block into `AGENTS.md`.
6. Verifies links, installed skills, the repo's check commands, and that each workflow step is ready.

Re-running it is safe: it only changes its own managed block, shows diffs for edited standards, and never updates third-party skills on its own. See [RECOMMENDATIONS.md](./skills/engineering/setup-ariel-skills/RECOMMENDATIONS.md) for what each recommendation installs.

## Skills

### Engineering

User-invoked:

- **[setup-ariel-skills](./skills/engineering/setup-ariel-skills/SKILL.md)**: Prepare this repo with my engineering standards, agent instructions, and the third-party skills that fit its stack. Safe to re-run to update.

Model-invoked:

- **[curate-agents-md](./skills/engineering/curate-agents-md/SKILL.md)**: Consolidate and audit a repo's agent instruction files so `AGENTS.md` is the single source and no `CLAUDE.md` shadows it.
- **[setup-pwa](./skills/engineering/setup-pwa/SKILL.md)**: Make a web app installable as a standalone PWA on Android, iOS, and desktop, with its own icon, name, and colors.
- **[write-doc](./skills/engineering/write-doc/SKILL.md)**: Write or evaluate a post or document so it is scannable, complete, and every claim is traceable, with a 1-10 score and fixes. Projects keep their own writing profiles in `docs/agents/write-doc.md`.

## Structure

- `skills/engineering/`: each skill folder holds a `SKILL.md` and `agents/openai.yaml` (Codex UI metadata)
- `scripts/link-skills.sh`: symlink skills into your agent directories for local development
- `scripts/validate-skills.py`: validate every `SKILL.md` against the Agent Skills spec (runs in CI)
- `docs/research/`: background research behind the standards

## Develop

```bash
git clone https://github.com/ArielDelRio/skills && cd skills
scripts/link-skills.sh
```

Links every skill into `~/.claude/skills` and `~/.agents/skills`, so edits here apply immediately. Validate after editing a `SKILL.md`:

```bash
pip install skills-ref==0.1.1
python3 scripts/validate-skills.py
```

## License

MIT
