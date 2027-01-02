# Profile mode

Create or update a project's `docs/agents/write-doc.md`: the profiles its documents follow. Run in the project's repo, on `/write-doc profile`, a request for a writing profile, or when the owner accepts the offer from [Suggest a profile](SKILL.md#suggest-a-profile).

## Fields

Every profile, built-in or project, has these fields, in this order:

| Field | Says |
| --- | --- |
| When it applies | Which documents use it |
| Reader | Who reads it and what they already know |
| Language and tone | The language it is written in, and its register (formal, informal, second person) |
| Parts, in order | Each part, required or optional, with its job |
| Length | The target size |
| Sources | How citations and the sources list appear |
| Visuals that render | What the destination renders, whether interactive blocks run, and where their rules live |
| Delivery | Where it goes, and its reversible form |
| Right parts | What the rubric's "right parts for its profile and kind" means here |

A field can point to an existing standard or guide instead of restating it ("Parts: as `docs/standards/documentation.md`"), or say "as `general`"; one "Everything else: as `<profile>`" line covers the fields not listed.

## File format

```markdown
# write-doc
<!-- write-doc v1.0.0 -->

- Default profile: blog-post
- Other kinds: decisions use `decision-record`; READMEs use the built-in `readme`.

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

- When it applies: architecture decisions
- Parts, in order: as `docs/adr/template.md`
- Everything else: as `blog-post`
```

Point to it from the project's `AGENTS.md` with one line: "Posts and documents: see `docs/agents/write-doc.md`."

## Steps

### 1. Inspect

Read the repo for evidence on each field:

- The documents already there (posts, guides, decision records), their structure, tone, language, and length.
- Any documentation standard or template (`docs/standards/`, `CONTRIBUTING.md`, ADR templates).
- Where documents go and what renders there: the renderer's config or code, the site generator, the tool the project writes to and any writing guide its tools provide.
- An existing `docs/agents/write-doc.md` and `AGENTS.md`.

Done when every field of each profile you will propose has evidence with its file path, or is marked as a question for the owner.

### 2. Ask

One short numbered round, only on what the owner alone decides: reader, tone, language, length, delivery, and which kinds of document get their own profile. Give each question your recommended answer from the evidence. Skip what the evidence settles.

Done when every question is answered or the owner accepts the recommendations.

### 3. Draft

Write the file in the repo's documentation language, in the format above, with `<!-- write-doc v<version> -->` (the skill's `metadata.version`) as its second line: each profile with every field, the default, the kinds that use another profile, and the `AGENTS.md` pointer line. Where a standard or guide already covers a field, point to it. Drop any line that would lower the fixed core or the rubric's caps. When updating, show the change as a diff against the current file.

Show the draft to the owner. Done when the owner has the full draft or diff.

### 4. Write

Once the owner agrees, write `docs/agents/write-doc.md` and add the pointer line to `AGENTS.md` if it isn't there. Leave them uncommitted unless the owner asks for a commit.

Done when both files are written and every profile covers all nine fields, each with a value, a pointer, or "as `<profile>`" (one "Everything else: as `<profile>`" line covers the rest).
