# Second Brain

Glossary for maintainers of the `second-brain` skill. Defines terms used in `SKILL.md`, templates, and documentation so everyone uses them with the same meaning. Not part of the installable folder: agents using the skill do not read this file.

The skill is project-agnostic. It installs a second brain in any repository — a versioned Obsidian vault plus the `AGENTS.md` protocol telling the agent to consult it before the code — and distills knowledge from `docs/`, `wiki/`, READMEs, and ADRs into it, round by round.

## Language

**Second brain**:
The vault plus the `AGENTS.md` protocol that tells the agent to consult it before searching the code.
_Avoid_: knowledge base, wiki

**Vault**:
The folder at the repository root whose name starts with `2_brain`, opened as a vault in Obsidian and versioned in git. The suggested name is `2_brain_<slug>`; the `2_brain` prefix is mandatory because the skill uses it to detect an existing vault.
_Avoid_: archive, brain folder

**Knowledge tree**:
The structure the skill creates inside the vault: `00-Map/`, module folders `NN-Name/` with their indexes and maps. Does not include content notes.
_Avoid_: hierarchy, folder structure

**Skeleton**:
The knowledge tree with all modules in `status: pending`.
_Avoid_: scaffold, vault template

**Module**:
An `NN-Name/` folder in the vault, organized by domain not by code layer, with a matching index note.
_Avoid_: section, category, topic folder

**Map**:
One of the two vault navigation notes: the Knowledge Map (general index of modules) or the Source Map (coverage of `docs/` and other sources).
_Avoid_: loose MOC, general index

**Source**:
A repository file (document, ADR, README) from which a note is or will be distilled, cited by path relative to the repo root. Never copied into the vault.
_Avoid_: origin, reference

**Status**:
A reliability contract in a note's frontmatter, from a closed list in English (`implemented`, `pending`, `superseded`...). The values are never translated because distillation and the block read them.
_Avoid_: state, situation

**Block**:
The section of `AGENTS.md` between markers `<!-- second-brain:start -->` and `<!-- second-brain:end -->`. It is the vault usage instruction agents read on each session. The skill adds it on installation without touching the rest of the file; if the markers already exist, it replaces only the section between them.
_Avoid_: protocol section, snippet

**Install**:
The skill's first phase: create the skeleton, gitignore, and block in a repository that does not yet have a vault. Happens once. If the vault already exists, the skill does not reinstall anything and goes straight to distillation.
_Avoid_: init, setup, bootstrap, complete

**Distill**:
The skill's second phase: read a source and write short, linked notes from it, only what the source says, with `status:` checked against the code it cites.
_Avoid_: summarize, import, migrate docs

**Round**:
A unit of distillation: a small batch of sources (up to 5 files or ~100 KB), distilled and recorded in the maps. Ends with a consistent vault so work can stop and resume.
_Avoid_: batch (only in prose), phase, iteration

**Daily use**:
Consult and update the vault during normal work. Does not go through the skill: guided by the block in `AGENTS.md`.
_Avoid_: maintenance by the skill
