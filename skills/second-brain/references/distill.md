# Phase 2 — Distill in Rounds

Read in step 7 of `SKILL.md`. Transforms sources listed in the Source Map into notes, **one round at a time**. Each round ends with a consistent vault: work can pause at the end of any round and resume later, in this session or another.

If the vault has customized `00-Map/Vault Conventions.md`, the writing rules there take precedence over this file.

## R0 — Locate

- Vault: the `2_brain*` folder at the root. If more than one exists, ask which one.
- Read `Vault Conventions.md`, `Source Map.md`, `Knowledge Map.md`, and module indexes. Do not read content notes, only indexes.

## R1 — Update the Source List

Run the source filter from step 3 of `SKILL.md` and compare with the lines between `<!-- second-brain:sources:start -->` and `<!-- second-brain:sources:end -->`:

- New file: add `| \`path\` | pending | — |`, maintaining byte order by path.
- Line whose file no longer exists: **do not delete**. Change the state to `superseded` and report it, citing the notes that point to it.
- Do not change the state of other lines on your own.

## R2 — Assemble the Round

1. Candidates: `pending` lines, then `partial`.
2. Order: first what feeds Architecture and Domain — root README, overview or architecture documents, ADRs —, then sources for each module, then the rest by path.
3. Size: up to **5 files or ~100 KB** total, whichever comes first. A file larger than that is a round by itself, distilled by sections, and stays `partial` until fully covered.
4. Destination: for each file, propose the module by path and titles (at this stage, read headings only). If no module fits, propose a new `NN-Name`; when creating it, use `assets/vault/module-index.md` and add it to the Knowledge Map table, the `Welcome` table, and `colorGroups` in `graph.json`, as in step 3.
5. Show the batch, destination for each file, and how many notes you expect to write. Ask for **one** confirmation.

## R3 — Read and Write

For each source in the batch:

1. Read the entire file, or this round's section.
2. Separate by topic: one note per topic, 2–5 KB, title in natural English. If a note on the same topic already exists, update it instead of creating another.
3. Write **only what the source says**. Mark anything you infer as an inference (`Inference:`). Distill, do not copy: no transcribed paragraphs.
4. Leave out what is not project knowledge: generic installation, badges, boilerplate.
5. Frontmatter: `tags` (the first is the module tag), `type` from a closed list, `status` (R4), `source` with the document and code files used in R4, `updated` with today's date.
6. Wikilinks to related notes and terms, including notes not yet written (backlog). End with `## Related`.

## R4 — Status Checked Against Code

Open **only** the code files the document cites: path, module, class, function, or named endpoint. To find a name, use exact search; do not scan the repository.

| What you found | `status:` |
|---|---|
| Code does what the document says | `implemented` |
| Only part is in code | `partially-implemented`, and the note says what is missing |
| Document describes a plan, or nothing was found | `planned` |
| Document and code disagree | `open`, with `> [!warning]` stating the disagreement |
| Document describes an arrangement already replaced | `superseded` |

- Code says what **is**; the document says the **intent**. On disagreement, the note describes both.
- `production` only when the source explicitly says it is in production.
- When in doubt, choose the least confident status.

## R5 — Update the Maps

- **Module index:** notes in "Notes", entry note in "Start here", backlog in "To write", sources in "Sources". On the first note of the module, change `status: pending` to `populated` and remove the pending callout.
- **Source Map:** line state — `distilled`, `partial`, `superseded`, or `live-source` for documents that change frequently — and `[[main note]]`.
- **Glossary:** each new domain term, with the name used in code when it appeared in R4.
- **Knowledge Map:** in "Entry points", one line per typical task this round covered (`Working on X? → [[Note]]`). On the first line, remove the callout.
- **Welcome:** when the first module leaves `pending`, remove the newly-created vault callout and change State to **Distilling**. When no `pending` or `partial` sources remain, change to **Distilled**.

## R6 — Close the Round

1. Report: notes created and updated, with the status of each; sources and their new states; disagreements found (`open`); how many sources remain.
2. Suggest committing the round with a message listing vault notes created or updated. Do not make the commit.
3. If sources remain, ask whether to proceed to the next round. If the user stops, give the phrase to resume: *"continue the second brain distillation"*.
4. With no sources left, say distillation is complete and that, from now on, the block in `AGENTS.md` guides vault consultation and updates.

## Common Mistakes

- Reading the entire repository to set status: open only what the source cites.
- Marking `implemented` without seeing the code.
- Copying source paragraphs instead of distilling.
- Creating a note without updating the module index and Source Map: the next round distills the same thing again.
- Round too large: context runs out mid-way and leaves maps inconsistent.
- Deleting a line from the Source Map.
