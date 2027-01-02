# Destinations

Check what the destination renders before choosing a format. A visual that doesn't render is worse than none.

| Destination | Diagrams and charts | Callouts | Notes |
| --- | --- | --- | --- |
| Studio | Self-contained `html live` block | Plain blockquote with a bold lead | GFM Markdown with sanitized HTML; no Mermaid, no `> [!NOTE]` |
| GitHub (README, issue, PR, wiki, `.md` in a repo) | Mermaid code block | `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]` | GFM tables and task lists |
| Unknown | A table, a numbered list, or an image with alt text | Plain blockquote with a bold lead | Plain Markdown and tables; no renderer-specific syntax |

## Studio

Verified against Studio origin/main `d1c8aa7`: posts render GFM Markdown with sanitized HTML, without Mermaid and without GitHub's `[!NOTE]` callouts.

- Call `get_writing_guide` before writing, and follow it for blocks, saving, and checking. It is the source of truth for Studio; when it and this file disagree, it wins.
- Diagrams and charts go in a self-contained `html live` block (inline SVG or HTML with its own styles, no external scripts), with a text equivalent beside it.
- Callouts: `> **Warning:** ...` or `> **Key point:** ...`.
- Saving a draft is the reversible form; publishing needs the owner's explicit word.

## GitHub

- Diagrams: a ```` ```mermaid ```` block. Keep it to one paragraph's worth of nodes, with short labels, so it stays readable on a phone.
- Callouts: `> [!NOTE]` and its siblings, one per key point, sparingly.
- The reversible form is a branch and a draft pull request, or a local file.

## Unknown destination

Write plain Markdown that any renderer shows correctly: headings, lists, tables, links, fenced code, blockquotes. Describe a diagram as a numbered list or a table, or ship it as an image with alt text. Say in the handover that the format was kept plain because the destination was unknown.
