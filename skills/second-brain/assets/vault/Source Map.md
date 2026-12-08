---
tags: [moc, process, coverage]
type: index
status: populated
updated: {{DATE}}
---

# Source Map

Which repository documents have already been distilled into notes in this vault.
It tells you what has **not** been read — the gap is more useful than the coverage.

States:

| state | meaning |
|---|---|
| `distilled` | The relevant content became a note. Reading the original is optional. |
| `partial` | Part became a note. The original still has uncovered content. |
| `pending` | Nobody has read it into the vault yet. |
| `superseded` | The document describes an arrangement that no longer holds. |
| `live-source` | Changes often; the note summarizes, the original rules. |

> [!important] The table records reading, not quality
> A `distilled` document can still be wrong. What tells you whether the information
> holds is the `status:` of the note that distilled it, not this table.

## Sources

The list below is maintained by the `second-brain` skill: seeded when the vault is
created and completed on each distillation round with new documents from `docs/`,
`wiki/`, READMEs and ADRs. Every file enters as `pending`; the state changes when
someone — person or agent — distills it. See [[Vault Conventions]] about the
markers.

<!-- second-brain:sources:start -->
| Document | State | Main note |
|---|---|---|
{{SOURCE_LINES}}
<!-- second-brain:sources:end -->

## Related

- [[00-Map]]
- [[Vault Conventions]]
- [[Knowledge Map]]
