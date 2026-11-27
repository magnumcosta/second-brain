# Como contribuir

Obrigado por ajudar a melhorar a second-brain. Aceitamos contribuições por pull request, incluindo documentação, templates, correções e relatos reproduzíveis de uso.

## Fluxo

1. Para mudanças grandes no comportamento, abra uma issue descrevendo o problema e a proposta antes de implementar.
2. Faça um fork e crie uma branch com nome descritivo.
3. Faça uma alteração focada. Mantenha a documentação em português e os templates junto da skill.
4. Execute `python3 scripts/validate.py` na raiz do repositório.
5. Abra um pull request com o motivo da alteração, o resultado esperado e a verificação realizada.
6. Responda aos comentários da revisão. A pessoa mantenedora decide sobre a incorporação.

## Ao alterar a skill ou os templates

- Use os termos definidos em [`CONTEXT.md`](CONTEXT.md), o glossário de quem mantém a skill. Se um termo mudar de sentido, atualize-o lá.
- Preserve as duas fases: a instalação só escreve estrutura; o conteúdo vem da destilação em rodadas, sempre com `fonte:` e `status:` conferido no código citado.
- Preserve a retomada: com um vault `2_brain*` existente, a skill nunca reinstala nem sobrescreve, só continua a destilação.
- Preserve o conteúdo de um `AGENTS.md` existente: a skill só acrescenta o bloco. O uso diário do vault é guiado por esse bloco, não pela skill.
- Se mudar um placeholder, atualize a instrução correspondente e a validação.
- Para mudanças de comportamento, use um repositório descartável e relate o cenário e o resultado. Não use dados privados nos exemplos.
- Verifique que a proposta de alterações aparece antes da escrita no projeto de teste.
- Teste os casos afetados: vault já existente, `.gitignore` e `AGENTS.md` existentes ou ausentes, `AGENTS.md` com o bloco de uma instalação anterior, retomada com fontes pendentes, documento novo depois da instalação e caminhos com espaços ou acentos.

A validação automática é estrutural: não executa o agente nem garante o resultado de uma sessão com a skill.

## Crédito

O histórico dos commits registra a autoria. Ao incorporar contribuições feitas em conjunto, preserve os autores e use trailers `Co-authored-by` quando aplicável, com consentimento para os dados de autoria usados.

Inclua no seu pull request uma entrada em `CONTRIBUTORS.md` com o nome público ou usuário do GitHub que deseja exibir e uma descrição curta da contribuição. Se preferir não aparecer nessa lista, indique isso no pull request. A manutenção confere a entrada durante a revisão; ela passa a integrar os créditos quando a contribuição é incorporada.

Documentação, testes, revisão e relatos que levem a melhorias também podem receber crédito. Para contribuições sem commit, a manutenção pode registrar a entrada em um pull request próprio, respeitando a preferência da pessoa.

## Licença e convivência

Ao enviar uma contribuição, disponibilize-a sob a licença MIT deste projeto e confirme que tem direito de compartilhá-la. Interaja com respeito e mantenha a discussão focada nas propostas e no trabalho.
