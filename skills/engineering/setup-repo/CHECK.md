# Check mode

Report how this repo differs from what `setup-repo` would leave it with, and write nothing. The repo's files, installed skills, dependencies and git state stay exactly as they are: every fix is a proposal for a later `/setup-repo` run or for this skill.

## Steps

1. **Baseline.** Record `git status --porcelain`.
2. **Agent files.** Run the `find` of step 0 in `SKILL.md`. Each `CLAUDE.md` is a finding, since it shadows `AGENTS.md`. Call the Skill tool with `writing-for-agents`, then audit each `AGENTS.md` with [AUDIT.md](./AUDIT.md). Done when every rule of `AUDIT.md` was checked against every line.
3. **Explore.** Step 1 of `SKILL.md` in full. Done when every recommendation is marked detected, not detected or ambiguous, with its signal.
4. **Compare.** Treat the detected recommendations, plus `core` and `architecture`, as accepted, and record a finding for each difference:
   - **Managed block**: missing; a version older than this skill's (list the `CHANGELOG.md` entries since that affect this repo); each line that differs from the template built for the accepted recommendations.
   - **Standards**: each managed file compared with its template, with the ignore rules of step 4 in `SKILL.md`; each standard an accepted recommendation adds that is missing.
   - **Skills**: each skill of an accepted recommendation that neither `skills-lock.json` nor a user-level install provides; each project skill no recommendation lists; each skill installed from another source.
   - **Verify**: the checks of step 5 in `SKILL.md`, reporting a missing dependency instead of installing it: links, verification commands, drift (`scripts/check-drift.sh`), and Matt's readiness checks unless the repo has no trace of his setup.
5. **Classify.** Put every finding, with its file and line, in one category:
   - **Repo should update**: the repo lags behind this skill. A `/setup-repo` run fixes it.
   - **Skill should absorb**: the repo does something better or new that this skill's templates lack.
   - **Skill is wrong**: a template, recommendation or check that contradicts the repo's sound practice.
6. **Report.** One line with the verdict (in sync, or the count per category), the findings grouped by category, and the three with the highest payoff. Confirm `git status --porcelain` matches the baseline; if a verification command left files behind, name them.

Done when every step above reached its criterion and the report names every finding.
