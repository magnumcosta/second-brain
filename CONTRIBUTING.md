# Contributing

Thank you for helping improve second-brain. We accept contributions via pull request, including documentation, templates, fixes, and reproducible usage reports.

## Workflow

1. For large behavior changes, open an issue describing the problem and proposal before implementing.
2. Fork the repo and create a branch with a descriptive name.
3. Make a focused change. Keep documentation in English and templates alongside the skill.
4. Run `python3 scripts/validate.py` from the repository root.
5. Open a pull request with the reason for the change, expected outcome, and verification performed.
6. Respond to review comments. The maintainer decides whether to merge.

## When Modifying the Skill or Templates

- Use terms defined in [`CONTEXT.md`](CONTEXT.md), the glossary for skill maintainers. If a term changes meaning, update it there.
- Preserve the two phases: installation only writes structure; content comes from distillation in rounds, always with `source:` and `status:` checked against cited code.
- Preserve resumability: with an existing `2_brain*` vault, the skill never reinstalls or overwrites, only continues distillation.
- Preserve the content of an existing `AGENTS.md`: the skill only adds the block. Daily vault use is guided by this block, not by the skill.
- If you change a placeholder, update the corresponding instruction and validation.
- For behavior changes, use a throwaway repository and report the scenario and result. Do not use private data in examples.
- Verify that the proposed changes are shown before writing in the test project.
- Test affected cases: existing vault, existing or missing `.gitignore` and `AGENTS.md`, `AGENTS.md` with a block from a previous installation, resuming with pending sources, new document after installation, and paths with spaces or accents.

Automatic validation is structural: it does not run the agent or guarantee the outcome of a skill session.

## Credit

Commit history records authorship. When incorporating jointly authored contributions, preserve the authors and use `Co-authored-by` trailers when applicable, with consent for the authorship data used.

Include in your pull request an entry in `CONTRIBUTORS.md` with the public name or GitHub username you want displayed and a brief description of the contribution. If you prefer not to appear in this list, say so in the pull request. The maintainer verifies the entry during review; it becomes part of the credits when the contribution is merged.

Documentation, tests, review, and reports leading to improvements can also receive credit. For contributions without commits, the maintainer can record the entry in a separate pull request, respecting your preference.

## License and Community

By submitting a contribution, you make it available under the MIT license of this project and confirm you have the right to share it. Interact with respect and keep discussion focused on proposals and work.
