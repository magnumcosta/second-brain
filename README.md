# second-brain

A skill that creates the **second brain of a project** and fills it: a versioned Obsidian vault alongside your code, with maps, conventions, and modules by domain, where existing documentation in `docs/`, `wiki/`, READMEs, and ADRs is distilled into short, linked notes.

The skill is called `second-brain`. The suggested vault name is `2_brain_<slug>`, but that is just a suggestion: any name starting with `2_brain` works, because the skill recognizes vaults by that prefix.

## Benefits

- **Knowledge as a graph, with no project overhead.** Notes are linked by wikilinks and form a graph: maps at the center, modules around them, each note linked to its neighbors. All of this is a Markdown folder versioned with your code, with no dependency, database, server, or build step. Opened in Obsidian, the folder displays the graph with a color per module; red links are notes still to be written.
- **Short context for the agent.** Instead of scanning the repository, the agent traverses the graph: opens the map, follows links to the subject module, and reads only short notes (2–5 KB) that point to the exact file. It reads less and finds relevant information faster.
- **Reuses existing documentation.** Documentation in `docs/` and `wiki/` at the project root, READMEs, and ADRs enter the Source Map and are distilled by the skill itself. Nothing is copied: notes cite the source by path, so there is no version divergence.
- **Shows what is done and what is not.** Each note carries a `status:` — `implemented`, `partially-implemented`, `planned`, `open`, `resolved`, `superseded` — checked against the code the document cites. The agent knows if something already exists, is still planned, or was reverted. The Source Map shows which documents have been distilled and which are pending.
- **Shared across the team.** The vault is in git, so everyone receives the same knowledge on each `pull`, and new team members start with the map instead of asking for explanations. Only each person's interface state (open tabs, favorites, trash) stays out, in `.gitignore`.
- **Each PR documents what changed in knowledge.** Every pull request or merge describes vault notes created or updated, or says "no vault changes". Code review becomes knowledge review too, and vault history tracks code history. The rule enters the `AGENTS.md` block, so agents write this on opening PRs.
- **Works with any agent.** The instruction lives in `AGENTS.md`, which agents read on each session.

### Example

Request to the agent: *"Fix the shipping calculation in checkout."*

1. `AGENTS.md` tells it to open the vault first: `Knowledge Map` → module `04-Checkout`.
2. The module index points to the note `Shipping — calculation rules.md`:

   ```yaml
   ---
   tags: [checkout, shipping]
   type: reference
   status: partially-implemented
   source: docs/checkout.md, src/checkout/shipping.py
   updated: 2026-08-07
   ---
   ```

3. The note says in a few lines what works today, what is still planned (for example, free shipping by region) and where the code is.
4. The agent reads only `src/checkout/shipping.py` and the relevant section of `docs/checkout.md`, makes the fix, and updates the note and `status:` in the same task.
5. In the PR description, it lists the updated note: *"Vault: updated `Shipping — calculation rules` (rounding fixed; free shipping by region remains planned)."*

Without the vault, the same request typically starts with a full-repository search and reading long documents, some already out of date.

## How It Works

The skill operates in two phases.

**1. Installation** — once per repository. It proposes the vault name and modules, shows everything, and asks for confirmation before writing. It creates:

- knowledge maps, source map, and glossary, plus writing conventions;
- Architecture and Domain modules, plus others inferred from folder names;
- Obsidian configuration with the graph colored by module, and `.gitignore` lines for interface state;
- the `AGENTS.md` block that tells agents to consult the vault before the code.

If the repository already has an `AGENTS.md`, it **is not deleted or replaced**. The skill only adds the block, between markers `<!-- second-brain:start -->` and `<!-- second-brain:end -->`, right after the first heading. The rest of the file stays as it was.

**2. Distillation in rounds** — right after installation, and resumable. Each round, the skill:

1. adds new documents from `docs/`, `wiki/`, READMEs, and ADRs to the Source Map;
2. picks a small batch of pending sources (up to 5 files or ~100 KB) and asks for confirmation;
3. writes notes in the right module, only with what the source says;
4. opens only the code files the document cites to set the `status:`;
5. updates the module index, Source Map, glossary, and entry points;
6. suggests a commit for the round and says how many sources remain.

Large projects do not fit in one session. To continue later, just ask *"continue the second brain distillation"*: with the vault already present, the skill does not reinstall anything and resumes where it left off.

**After that**, day-to-day work does not go through the skill: the `AGENTS.md` block makes agents consult the vault and update notes alongside code.

## Installation

> **Upgrading from the Portuguese version:** vaults created with it are not compatible. File names, placeholders, frontmatter fields, status values and Source Map markers are now in English, so the skill cannot resume distilling an older vault until you rename them.

Download or clone this repository. The installable folder is [`skills/second-brain/`](skills/second-brain/): keep `SKILL.md` and the `assets/` and `references/` folders together.

For agents that recognize `~/.agents/skills/`, copy this folder to `~/.agents/skills/second-brain/`. On Linux or macOS, from the repository root:

```bash
mkdir -p "$HOME/.agents/skills"
if [ -e "$HOME/.agents/skills/second-brain" ]; then
  echo 'Installation already exists. Back it up before replacing it.'
else
  cp -R skills/second-brain "$HOME/.agents/skills/second-brain"
fi
```

If your agent uses a different skills directory, copy the folder there instead. Discovery and invocation depend on your agent; see its documentation.

## Usage

Open the repository that will receive the vault and ask the agent:

> Use the second-brain skill to create the knowledge vault for this project. Show the vault name, modules, and proposed changes before writing.

At the end of installation, the skill offers to start distillation. To resume in another session:

> Continue the second brain distillation.

The agent follows the instructions in [`SKILL.md`](skills/second-brain/SKILL.md) and, during distillation, [`references/distill.md`](skills/second-brain/references/distill.md). Templates in `assets/` are copied literally, replacing their placeholders. Placeholders in the skill repository itself are intentional.

Open the vault folder as a vault in Obsidian to navigate the graph. Modules still marked `pending` have no notes: go directly to the source for those.

## Contribute via Pull Request

Fixes, template improvements, documentation, and usage reports are welcome. Fork the repo, prepare your change on a branch, and open a pull request explaining the issue and how you verified the fix.

See the [contribution guide](CONTRIBUTING.md) and [credits](CONTRIBUTORS.md). Contributing via pull request does not require write access to the repository. All contributions are reviewed before being merged.

## Validation

With Python 3.11 or higher, no dependencies to install:

```bash
python3 scripts/validate.py
```

The check verifies structure, JSON files, and template placeholders. Continuous integration runs the same command on pull requests. This does not replace testing behavior changes with an agent in a throwaway repository.

## Author

Created by [Magnum Costa](https://github.com/magnumcosta).

## License

[MIT](LICENSE).
