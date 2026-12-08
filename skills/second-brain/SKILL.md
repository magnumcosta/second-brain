---
name: second-brain
description: Use when the user asks to create or install a second brain, the Obsidian vault, or project knowledge tree, to make AGENTS.md consult a vault before code, or to distill docs/, wiki/, READMEs and ADRs into notes — including resuming distillation of an existing 2_brain* vault.
---

# second-brain

Installs a second brain in a repository and distills into it the knowledge from `docs/`, `wiki/`, READMEs, and ADRs. Two phases:

1. **Installation** (steps 0–6, once per repository): versioned Obsidian vault, `.gitignore` and block in `AGENTS.md`. Structure only, with modules marked `pending`.
2. **Distillation in rounds** (step 7): sources become short notes, with `status:` checked against code. Resumable: if the vault already exists, the skill goes straight to this and resumes where it left off.

Consulting and updating the vault in daily work does not go through this skill. The `AGENTS.md` block tells agents to consult the vault before code — agents read this block on every session. So the skill **only adds** this block to `AGENTS.md`: it never deletes, replaces, or rewrites what is already there.

All template text is in `assets/` (relative to this folder). Copy it literally and replace only the `{{PLACEHOLDERS}}`. Never rewrite a template's text.

## Step 0 — Pre-check

1. Repository root: `git rev-parse --show-toplevel`. Outside a git repo, ask if work continues in the current directory; if so, skip step 4.
2. If a `2_brain*/` folder exists at the root, **do not reinstall anything**: do not recreate or overwrite vault files, `.gitignore`, or `AGENTS.md`. Say "An existing `<folder>/` was found; I will continue distillation." and go straight to step 7.

## Step 1 — Inspect and Propose

Look at names only: top-level directories, `apps/`, `packages/`, `services/`, `src/`, manifests, README, `docs/`. **Do not read code.**

Propose and ask for confirmation of:

- **Project display name** (`{{PROJECT}}`): H1 from README or name in manifest; without them, the root directory basename.
- **Slug**: root basename, lowercase, no accents, separators like `_`. Suggested vault name: `2_brain_<slug>`. It is just a suggestion: the user can choose another name, as long as it starts with `2_brain`, the prefix detected in step 0. If the basename is generic (`app`, `src`, `t1`), say so and suggest a slug based on the display name; the user decides.
- **Modules**: always `01-Architecture` and `02-Domain`, plus up to 10 inferred domain modules (`03-...`). Name as `NN-Name` in ASCII, no accents. By domain, never by code layer: no `Backend/` or `Frontend/`.
- **Purpose** (`{{PURPOSE}}`) of each module: one sentence. For the fixed ones: Architecture — "How the system is organized and why." Domain — "The core business concepts and how they relate." For inferred ones, only what the folder name guarantees, without asserting behavior: "Notes on `apps/orders/`."

## Step 2 — Plan and Single Confirmation

Show everything before writing: file tree to create, new `.gitignore` lines, `AGENTS.md` block with insertion or replacement diff. Ask for **one** confirmation.

## Step 3 — Write the Vault

Placeholders: `{{VAULT}}` (vault name confirmed in step 1), `{{PROJECT}}`, `{{DATE}}` (YYYY-MM-DD today), `{{NN_NAME}}` (module folder name), `{{PURPOSE}}`, `{{TAG}}`, `{{FOLDER_TABLE}}`, `{{MODULE_TABLE}}`, `{{SOURCE_LINES}}`. All `{{...}}` must disappear: at the end, none can remain in any created file.

Fixed order: vault → `.gitignore` → `AGENTS.md`. Edits to shared files come last, so a failure leaves only a deletable vault.

| Destination in `<vault>/` | Template |
|---|---|
| `.obsidian/app.json`, `appearance.json`, `core-plugins.json` | `assets/obsidian/` (copy) |
| `.obsidian/graph.json` | `assets/obsidian/graph.json`, filling `colorGroups` |
| `_assets/.gitkeep` | empty file |
| `00-Map/00-Map.md`, `Knowledge Map.md`, `Source Map.md`, `Glossary.md`, `Vault Conventions.md` | `assets/vault/` |
| `Welcome.md` | `assets/vault/Welcome.md` |
| `NN-Name/NN-Name.md` per module | `assets/vault/module-index.md` |

- `{{FOLDER_TABLE}}` (Welcome), in this order: `| \`00-Map/\` | General index, glossary, conventions and source map |`, one line `| \`NN-Name/\` | purpose |` per module, and `| \`_assets/\` | Diagrams — **binaries, not notes** |`.
- `{{MODULE_TABLE}}` (Knowledge Map): `| [[NN-Name]] | purpose |` per module.
- `{{TAG}}` for the index: module name, lowercase, kebab-case, no number or accents (`05-Invoices` → `invoices`).
- `graph.json`: save with 2-space indentation. `colorGroups`: one group per folder, `{"query":"path:NN-Name","color":{"a":1,"rgb":N}}`. `00-Map` = 16777215; modules, in order, cycle through 5431378, 4239306, 14701138, 5099519, 3055316, 15843935, 12093695, 9019903, 16750592, 10851452, 15277667, 16007990.
- **Source Map** (`{{SOURCE_LINES}}`): run `git ls-files --cached --others --exclude-standard` (outside a git repo, use `find` ignoring `.git`, `node_modules`, `venv`, and `.venv`) and keep the **sources**: `.md` under `docs/` and under `wiki/`; `.md` in any folder named `adr` or `adrs`, including at root; and `README*` files at any level. Exclude the vault itself. One line per file, sorted by full path in byte order: `| \`path\` | pending | — |`. If none, leave only the header and remove the placeholder line. During installation, never mark `live-source` or any other status: statuses change during distillation.

## Step 4 — `.gitignore`

From the lines in `assets/gitignore-lines.txt`, with `{{VAULT}}` already replaced, add to the end only lines that do not yet exist (compare the whole line). Include the comment only if lines were added. No markers. If the file does not end in a newline, add one before; if it does not exist, create it. Do not touch agent tool folders.

## Step 5 — `AGENTS.md`

The block is the instruction that makes agents use the vault. It is **added**: existing `AGENTS.md` content stays intact, never deleted, rewritten, or reordered. Do not create or edit other agent instruction files.

Use `assets/agents-block.md` with `{{VAULT}}` replaced.

- File does not exist: create with `# Project context protocol`, blank line, block.
- Already has a pair of markers `<!-- second-brain:start -->` … `<!-- second-brain:end -->` (leftover from an installation whose vault was deleted): replace only that section, markers included, with the new block. Do not insert another. If markers are duplicated or out of order, **warn and do not modify**.
- Already has an equivalent section without markers (heading `Second brain` or path `2_brain`): **warn and do not insert**, to avoid duplication.
- In all other cases: insert the block right after the first H1 (or at the top if no H1 exists), with a blank line before and after.

## Step 6 — Report

List each file created or modified, the lines that entered `.gitignore`, how many sources were seeded, and what happened with the `AGENTS.md` block: inserted, replaced, or not inserted, and why. Say that installation is complete and the block in `AGENTS.md` now makes agents consult the vault. Then offer to start the first distillation round (step 7). If the user prefers to stop, give the phrase to resume: *"continue the second brain distillation"*.

## Step 7 — Distill in Rounds

Read `references/distill.md` (relative to this folder) and follow it. It covers: updating the source list with new documents, assembling a small round, writing notes, checking `status:` against cited code, updating maps, and closing the round in a state where work can pause and resume.

## Common Mistakes

- Reading code to propose modules: inspection is names only.
- Reinstalling or overwriting files in an existing vault: with vault present, the skill goes straight to distillation.
- Rewriting a template's text instead of copying it.
- Marking `live-source` or `distilled` in the Source Map during installation: everything starts `pending`.
- Editing `.gitignore` or `AGENTS.md` before the vault is complete.
- Deleting, replacing, or rewriting existing `AGENTS.md` content: the skill only adds the block.
- Inserting a second block when markers already exist: replace the section between them.
- Writing content notes during installation: content only in step 7, with `source:` and status checked.
- Using the skill to consult the vault in daily work: that is guided by the block in `AGENTS.md`.
