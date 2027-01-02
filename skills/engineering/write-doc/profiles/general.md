# Profile: general

- **When it applies**: no other profile matches; the default.
- **Reader**: whoever the brief names; assume a smart reader new to the subject unless told otherwise.
- **Language and tone**: the owner's language; plain and direct.

## Parts, in order

These are jobs, not mandatory headings: a short post can do the first three in its opening paragraph.

| Part | Required | Job |
| --- | --- | --- |
| Title | Yes | Says the subject and the point |
| Opening | Yes | The conclusion or main idea first, then the objective and who it is for |
| Scope | Yes | What it covers, and what the reader might expect but won't find |
| Body | Yes | One idea per section; headings that carry meaning, not labels |
| Evidence | When there are claims | Example, data, code, screenshot, or test result beside the claim it supports |
| Close | When there is a next step, limit, or open question | What to do or decide next; limits and open questions, only if they exist |
| Sources | When anything is cited | Numbered, each cited inline where it is used |

A multi-page document adds a short summary at the top, a contents list, sections that can be read alone, appendices for detail that interrupts the argument, and a glossary only if terms need it.

## Length

As short as the objective allows. A post: 300 to 700 words, and under 400 when the owner asks for it short. Several pages only when the objective needs them, and then with the multi-page parts.

## Sources

Needs a citation: external facts, numbers, quotes, and claims about how a third-party tool behaves. Shown as inline numbered citations (`[1]`) to the exact page, and a numbered sources list at the end: title, publisher or author, link, access date. Repo files: path plus commit.

## Visuals that render

Check the destination before choosing a format.

| Destination | Diagrams and charts | Callouts |
| --- | --- | --- |
| GitHub (issue, PR, wiki, `.md` in a repo) | Mermaid code block | `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]` |
| Unknown | A table, a numbered list, or an image with alt text | Plain blockquote with a bold lead (`> **Warning:** ...`) |

Interactive blocks don't run here.

For an unknown destination, write plain Markdown that any renderer shows correctly (headings, lists, tables, links, fenced code, blockquotes) and say in the handover that the format was kept plain for that reason.

## Delivery

A local file, or an uncommitted change in a repo: the reversible form. Commit, push, or open a pull request only when the owner asks.

## Right parts

All required parts above, in order, shaped by the dominant kind in [KINDS.md](../KINDS.md); the multi-page parts when the document runs past about two pages.
