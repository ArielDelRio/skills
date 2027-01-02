# Profile: studio-post

- **When it applies**: a post in Studio.
- **Reader**: the audience of the Studio project the post goes to; ask only if the brief leaves it open and it changes the post.
- **Language**: the owner's.

Call Studio's `get_writing_guide` before writing, and follow it for blocks, saving, and checking. It is the source of truth for Studio; where it and this file disagree, it wins. If it can't be reached, say so in the handover and follow this file.

## Parts, in order

The full structure of [general](general.md): title, opening with the conclusion, scope, body, evidence beside claims, close when it has content, numbered sources. A long post adds the multi-page parts.

## Length

One screen to a few pages, as the objective needs.

## Sources

As [general](general.md): inline numbered citations to the exact page and a sources list with title, publisher or author, link, access date.

## Visuals that render

Verified against Studio origin/main `d1c8aa7`: posts render GFM Markdown with sanitized HTML, without Mermaid and without GitHub's `[!NOTE]` callouts.

- Tables and lists: GFM.
- Diagrams and charts: a self-contained `html live` block (inline SVG or HTML with its own styles, no external scripts), with a text equivalent beside it.
- Callouts: a plain blockquote with a bold lead (`> **Key point:** ...`).

## Delivery

Saved as a draft: the reversible form. Publishing needs the owner's explicit word.

## Right parts

Everything [general](general.md) requires, with each diagram or chart in an `html live` block that renders.
