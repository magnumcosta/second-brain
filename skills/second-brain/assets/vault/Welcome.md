---
tags: [entry]
type: entry
updated: {{DATE}}
---

# Knowledge Base — {{PROJECT}}

👉 **Start with [[Knowledge Map]]**

This vault distills the documentation and code of {{PROJECT}} into short,
linked notes. It **does not replace** the source: it points to it. What it adds
is what a long document cannot hold: why a decision was made, what has been
reverted, and where documentation and code disagree.

## Structure

| Folder | Contents |
|--------|----------|
{{FOLDER_TABLE}}

## How to Read

The `status:` field in the frontmatter is a reliability contract:

- `implemented` / `production` → describes the system **as it is**
- `partially-implemented` → part is intent; check the code
- `planned` → intent; do not assume it exists
- `open` → known disagreement, unresolved
- `superseded` → reverted decision; read as history, not state
- `pending` → module declared, no notes; go to the source

The `source:` field points to the origin file in the repository, always as a
relative path from root. Repo Markdown is **never copied** here — see
[[Vault Conventions]].

> [!info] The vault was just created and has no content notes yet
> All modules are `pending`. Red links in the graph are declared backlog,
> not errors.

## State

**Skeleton** — module folders, maps, and conventions created. Source coverage
tracked in [[Source Map]].
