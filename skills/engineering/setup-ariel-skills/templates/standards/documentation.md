<!-- setup-ariel-skills v<version> -->
# Documentation

## Scope and authority

Apply this standard when writing or changing a README, a guide or a reference page, and when a code change alters what a user of the repo must know: a package consumer, a service operator, an API caller. Code comments belong to [Software design philosophy](software-design-philosophy.md), the rationale behind decisions to ADRs, and agent instructions to `AGENTS.md`.

The reader is a developer or an agent who wants to use the project, not change it. Both read the same files: an agent fetches one file at a time and follows links, so every rule below serves both.

## The README is the interface

A README is to a project what `index.ts` is to a module: the short surface that says what the project does and how to use it, while the detail lives behind it. The README alone gets the reader to a working result, and points to the one page they need next. In order, it holds:

1. **What it does**: one sentence on what it is and for whom, then a table of capabilities with one row per concept (for example **Providers**, **Database**) and the supported values separated by ` · `, not prose. Name each value once.
2. **Install**: the command to install or run it, the runtime, and any peers with their ranges.
3. **Quickstart**: the shortest path from nothing to a working result. Numbered, copyable steps with complete code and one path, no options. It ends with something the reader can see working.
4. **Interface**: every public entry point (export, command, endpoint, environment variable) on one line, linked to its reference.
5. **Guides**: one line per task, linked.
6. **Update**: the versioning policy and a link to the changelog.

Target a five-minute read, around 150 lines. When a section only serves one task, move it to a guide.

## Four kinds of documents

Each document is one of the four kinds of [Diátaxis](https://diataxis.fr). Mixing them is what makes docs hard to follow: a reader looking for a parameter has to wade through a story, and a reader following steps runs into a table of every option.

| Kind | Answers | Lives in | Rules |
| --- | --- | --- | --- |
| Quickstart | How do I start? | `README.md` | One path, no alternatives, no explanation beyond a clause. |
| Guide | How do I do X? | `docs/guides/<task>.md` | One task per file, titled with the goal ("Protect routes in Hono"). Steps and complete examples. Link to the reference for options, never copy its tables. |
| Reference | What exactly does X take, return and throw? | `docs/reference/<entry>.md` | One file per entry point. Complete, in the fixed format below, no narrative. |
| Explanation | Why is it like this? | `docs/adr/` | ADRs. Guides and reference link to them in one sentence. |

## Reference format

Every public entry point appears exactly once in the reference. Each has a heading with its name, one sentence on what it does, the tables that apply below, and one minimal example.

| Entry | Tables |
| --- | --- |
| Function or method | Signature; parameters (`Name`, `Type`, `Default`, `Description`); return value; errors, split into thrown and returned. |
| Configuration object | Options (`Option`, `Type`, `Required` or default, `Description`). |
| Component or hook | Props, or returned fields (`Name`, `Type`, `Description`). |
| Type | Its definition, copied from the code. |
| HTTP endpoint | Method and path, authentication, request body, responses by status. |
| CLI command | Usage line, flags, behavior without a terminal (stdin), exit codes. |
| Environment variable | Name, required or optional, format, what it controls. |
| Error code | `Code`, when it happens, what the reader should do. |

Copy names and types from the code. When the code carries TSDoc, the reference and the TSDoc say the same thing. Behavior that is built in and not configurable (limits, timeouts, defaults) goes under the entry it affects.

## Writing for developers and agents

- **Each page stands alone.** An agent may read only that file. State prerequisites as links (`Needs [Password Reset](../reference/server.md#passwordreset) configured`), never "as above".
- **Headings are search terms**: the export name or the task, not "Overview" or "More".
- **Examples are complete**: imports included, real values, runnable as pasted. Use the same names across all docs (`auth`, `authClient`).
- **Each fact once.** Link to where it lives instead of repeating it; repeated facts drift apart.
- **Plain sentences**: present tense, second person, one idea each. No marketing.
- **Tables for parallel facts, prose for sequences.**
- **Relative links**, so the docs work on GitHub, in the npm tarball and offline.

## Layout

```text
README.md            the interface
docs/
  guides/<task>.md
  reference/<entry>.md
  adr/               explanation; may live at the repo root
```

In a repo that holds a package, the package's own `README.md` and `docs/` serve its consumers; the root README serves contributors and links to the package README. Standards and ADRs stay at the repo root.

## Published packages

Apply this section when the repo publishes a package.

- The package README is the npm page; it follows the README rules above.
- The interface section lists each subpath export (`./server`, `./client`) and each `bin` command, linked to its reference file.
- `docs/` is listed in `files`, so it ships in the tarball and an agent reads `node_modules/<package>/docs/` without network access. ADRs and standards stay out.
- A PR that changes the exports updates the reference in the same PR.

## Verification

- The README has, in order: what it does, install, quickstart, interface, guides, update. It runs to roughly 150 lines.
- Every public entry point has exactly one reference entry, and the README interface section links to each reference file.
- Each guide covers one task and links to the reference instead of repeating its tables.
- The quickstart runs as written: a test, an example project or CI exercises the same steps.
- Every relative link resolves.
- A published package lists `docs` in `files`.
