# Profile mode

Create or update a project's `docs/agents/write-doc.md`: the profiles its documents follow. Run in the project's repo, on the profile command (`/write-doc profile` in Claude Code, `$write-doc profile` in Codex), a request for a writing profile, or when the owner accepts the offer from [Suggest a profile](SKILL.md#suggest-a-profile).

## Fields

Every profile, built-in or project, has these fields, in this order:

| Field | Says |
| --- | --- |
| When it applies | The document's **use**: which documents take this profile |
| Reader | Who reads it and what they already know |
| Language and tone | The language it is written in, and its register (formal, informal, second person) |
| Parts, in order | Each part, required or optional, with its job |
| Length | The target size |
| Sources | What needs a citation, and how citations and the sources list appear |
| Visuals that render | What the destination renders, whether interactive blocks run, and where their rules live |
| Delivery | Where it goes, and its reversible form |
| Right parts | What the rubric's "right parts for its profile and kind" means here |

A field can point to an existing standard or guide instead of restating it ("Parts: as `docs/standards/documentation.md`"), or say "as `general`"; one "Everything else: as `<profile>`" line covers the fields not listed.

## File format

```markdown
# write-doc
<!-- write-doc v<version> -->

- Default profile: blog-post

## Profile: blog-post

- When it applies: posts on the team blog
- Reader: engineers in other teams; know our stack, not this service
- Language and tone: English, plain and direct
- Parts, in order: as `general`
- Length: under 1,200 words
- Sources: as `general`
- Visuals that render: GFM and Mermaid; interactive blocks don't run
- Delivery: a Markdown file in `blog/drafts/`, then a draft pull request when the owner asks
- Right parts: as `general`

## Profile: decision-record

- When it applies: architecture decision records
- Parts, in order: as `docs/adr/template.md`
- Everything else: as `blog-post`
```

`Default profile: none` is also valid: documents that no profile's use matches then choose as the skill says. Point to the file from the project's `AGENTS.md` with one line: "Posts and documents: see `docs/agents/write-doc.md`."

## Update an existing file

Read an existing file as it is. A missing or older stamp, a field under another name (`Language` for "Language and tone"), top-level lines beyond the default (`Documents go to`, `Delivery`), and extra sections (a section on how to capture ideas) are all valid. Keep what the owner wrote and propose only:

- fields no line covers yet;
- the current stamp;
- flags on lines that lower the fixed core (claims without sources, invented facts). Lines that narrow it (gaps become open questions, a shorter length, one question round) stay.

## Steps

### 1. Inspect

Read the repo for evidence on each field:

- The documents already there (posts, guides, decision records), their structure, tone, language, and length.
- Any documentation standard or template (`docs/standards/`, `CONTRIBUTING.md`, ADR templates).
- Where documents go and what renders there: the renderer's config or code, the site generator, the tool the project writes to and any writing guide its tools provide.
- An existing `docs/agents/write-doc.md` and `AGENTS.md`. See [Update an existing file](#update-an-existing-file).

Done when every field of each profile you will propose has evidence with its file path, or is marked as a question for the owner.

### 2. Ask

One round of at most three numbered questions, only on what the owner alone decides and the evidence doesn't settle: reader, tone, language, length, delivery, which uses get their own profile. Give each question your recommended answer from the evidence. Skip what the evidence settles.

Done when every question is answered or the owner accepts the recommendations.

### 3. Draft

Write the file in the repo's documentation language, in the format above, with `<!-- write-doc v<version> -->` (the skill's `metadata.version`) as its second line: each profile with every field, the default, and the `AGENTS.md` pointer line. Where a standard or guide already covers a field, point to it. Flag any line that would lower the fixed core or the rubric's caps; the skill ignores such lines. When updating, show the change as a diff against the current file.

Show the draft to the owner. Done when the owner has the full draft or diff.

### 4. Write

Once the owner agrees, write `docs/agents/write-doc.md` and add the pointer line to `AGENTS.md` if it isn't there. Leave them uncommitted unless the owner asks for a commit.

Done when both files are written and every profile covers all nine fields (under any name), each with a value, a pointer, or "as `<profile>`" (one "Everything else: as `<profile>`" line covers the rest).
