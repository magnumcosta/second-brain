<!-- second-brain:start -->
## Second brain

For every request in this repository, consult the Vault at
`{{VAULT}}/` first. `{{VAULT}}` is the project's first layer of
context and must be used before searching the source code.

### How to consult it

1. Start from `{{VAULT}}/00-Mapa/Mapa do Conhecimento.md` and
   `{{VAULT}}/00-Mapa/Mapa das fontes.md`.
2. Follow only the Maps of Content and the notes related to the request.
3. Use each note's `fonte:` field to locate the actual files you need.
4. Read and change only the files indicated or directly related to the
   request. Do not sweep the whole repository without need.
5. Weigh the note's `status:` (`implementado`, `producao`,
   `parcialmente-implementado`, `planejado`, `aberto`, `resolvido`,
   `superado`, `em-uso`, `populado`, `pendente`) before treating it as
   authoritative — it is a reliability contract, not decoration. A module or
   note with `pendente` is a declared placeholder, not knowledge: read the
   source directly. Do the same for a source's coverage state in
   `Mapa das fontes.md` (`destilado`, `parcial`, `pendente`, `superado`,
   `fonte-viva`): it tells you whether the underlying file still needs a direct
   read.

### When answering or implementing

- State which `{{VAULT}}` notes informed the analysis.
- Distinguish facts found, inferences, and decisions still pending.
- For code changes, use the Vault to bound the scope, then confirm behavior
  in the files and tests the notes point to.
- After a change that falls within the note's own scope, update that note in
  `{{VAULT}}` as part of the same task — do not leave the Vault
  describing a state the change just made false.
- In every pull request or merge description, list the `{{VAULT}}` notes
  created or updated, or state that no vault note was affected.

System, developer, and user instructions take precedence over this protocol.
<!-- second-brain:end -->
