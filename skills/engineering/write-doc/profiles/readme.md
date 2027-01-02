# Profile: readme

- **When it applies**: a repository or npm package `README.md`.
- **Reader**: a developer or agent deciding whether to use the project, then getting it running.
- **Language**: the repo's existing documentation language; English if none.

If the repo has its own documentation standard (for example `docs/standards/documentation.md`, written by `setup-ariel-skills`), follow it: it wins over this file.

## Parts, in order

| Part | Required | Job |
| --- | --- | --- |
| Title and one-line description | Yes | What it is and what it does |
| Install | Yes | The one command or steps to get it |
| Quickstart | Yes | One path to a working result, no alternatives |
| Interface | Yes | The public entry points, each linked to its reference |
| Guides | Optional | Links to how-to pages for common tasks |
| Update | When versioned | How to upgrade, and where the changelog is |

## Length

Around 150 lines; detail moves to linked pages.

## Sources

Only for external claims (performance figures, compatibility, comparisons): inline links to the exact page. The project's own behaviour is shown by examples that run, not cited.

## Visuals that render

- On GitHub: GFM, Mermaid code blocks, and `> [!NOTE]`-style alerts.
- On the npm page the same README renders too; keep to plain GFM (tables, fenced code, lists) for anything the npm reader needs, since Mermaid and GitHub alerts are GitHub features.

## Delivery

An edit in a branch, offered as a draft pull request or left as a local change for review: the reversible form.

## Right parts

The parts above in order, or the repo standard's parts when it has one; an install command and a quickstart that run.
