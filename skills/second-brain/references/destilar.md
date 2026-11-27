# Fase 2 — Destilar em rodadas

Lido no passo 7 do `SKILL.md`. Transforma as fontes listadas no Mapa das fontes em notas, **uma rodada por vez**. Cada rodada termina com o vault consistente: dá para parar no fim de qualquer rodada e retomar depois, nesta ou em outra sessão.

Se o vault já personalizou `00-Mapa/Convenções do vault.md`, as regras de escrita de lá valem acima das deste arquivo.

## R0 — Localizar

- Vault: a pasta `2_brain*` na raiz. Havendo mais de uma, pergunte qual.
- Leia `Convenções do vault.md`, `Mapa das fontes.md`, `Mapa do Conhecimento.md` e os índices dos módulos. Não leia as notas de conteúdo, só os índices.

## R1 — Atualizar a lista de fontes

Rode o filtro de fontes do passo 3 do `SKILL.md` e compare com as linhas entre `<!-- second-brain:fontes:start -->` e `<!-- second-brain:fontes:end -->`:

- Arquivo novo: acrescente `| \`caminho\` | pendente | — |`, mantendo a ordem de bytes pelo caminho.
- Linha cujo arquivo não existe mais: **não apague**. Mude o estado para `superado` e avise no relatório, citando as notas que apontam para ele.
- Não mude por conta própria o estado das demais linhas.

## R2 — Montar a rodada

1. Candidatas: linhas `pendente`, depois `parcial`.
2. Ordem: primeiro o que alimenta Arquitetura e Domínio — README da raiz, documentos de visão geral ou arquitetura, ADRs —, depois as fontes de cada módulo, depois o resto pelo caminho.
3. Tamanho: até **5 arquivos ou cerca de 100 KB** somados, o que vier primeiro. Um arquivo maior que isso é uma rodada sozinho, destilado por seções, e fica `parcial` até ser coberto por inteiro.
4. Destino: para cada arquivo, proponha o módulo pelo caminho e pelos títulos (nesta etapa, leia só os headings). Se nenhum módulo serve, proponha um novo `NN-Nome`; ao criá-lo, use `assets/vault/modulo-indice.md` e acrescente-o à tabela do Mapa do Conhecimento, à do `Bem-vindo` e a `colorGroups` do `graph.json`, como no passo 3.
5. Mostre o lote, o destino de cada arquivo e quantas notas espera escrever. Peça **uma** confirmação.

## R3 — Ler e escrever

Para cada fonte do lote:

1. Leia o arquivo inteiro, ou a seção desta rodada.
2. Separe por assunto: uma nota por assunto, 2–5 KB, título em português natural. Se já existe nota do mesmo assunto, atualize-a em vez de criar outra.
3. Escreva **só o que a fonte diz**. O que você deduzir vai marcado como inferência (`Inferência:`). Destile, não copie: nada de parágrafos transcritos.
4. Deixe de fora o que não é conhecimento do projeto: instalação genérica, badges, boilerplate.
5. Frontmatter: `tags` (a primeira é a tag do módulo), `tipo` da lista fechada, `status` (R4), `fonte` com o documento e os arquivos de código usados no R4, `atualizado` com a data de hoje.
6. Wikilinks para as notas e termos relacionados, inclusive notas que ainda não existem (são backlog). Termine com `## Relacionado`.

## R4 — Status conferido no código

Abra **só** os arquivos de código que o documento cita: caminho, módulo, classe, função ou endpoint nomeado. Para achar um nome, use busca exata; não varra o repositório.

| O que você viu | `status:` |
|---|---|
| O código faz o que o documento diz | `implementado` |
| Só parte está no código | `parcialmente-implementado`, e a nota diz o que falta |
| O documento descreve um plano, ou nada foi encontrado | `planejado` |
| Documento e código discordam | `aberto`, com `> [!warning]` cuja frase afirma a divergência |
| O documento descreve um arranjo já substituído | `superado` |

- O código diz o que **é**; o documento diz a **intenção**. Na divergência, a nota descreve os dois.
- `producao` só quando a fonte disser explicitamente que está em produção.
- Na dúvida, escolha o status menos confiante.

## R5 — Atualizar os mapas

- **Índice do módulo:** as notas em "As notas", a de entrada em "Comece por", o backlog em "A escrever", as fontes em "Fontes". Na primeira nota do módulo, troque `status: pendente` por `populado` e remova o callout de pendência.
- **Mapa das fontes:** estado da linha — `destilado`, `parcial`, `superado`, ou `fonte-viva` para documento que muda com frequência — e `[[nota principal]]`.
- **Glossário:** cada termo de domínio novo, com o nome usado no código quando ele apareceu no R4.
- **Mapa do Conhecimento:** em "Portas de entrada", uma linha por tarefa típica que a rodada cobriu (`Vai mexer em X? → [[Nota]]`). Na primeira linha, remova o callout.
- **Bem-vindo:** quando o primeiro módulo sair de `pendente`, remova o callout de vault recém-criado e troque o Estado para **Em destilação**. Quando não restar fonte `pendente` nem `parcial`, troque para **Destilado**.

## R6 — Fechar a rodada

1. Relate: notas criadas e atualizadas, com o status de cada uma; fontes e seus novos estados; divergências encontradas (`aberto`); quantas fontes ainda faltam.
2. Sugira commitar a rodada, com uma mensagem que liste as notas do vault criadas ou atualizadas. Não faça o commit.
3. Restando fontes, pergunte se segue para a próxima rodada. Se o usuário parar, diga a frase para retomar: *"continue a destilação do second brain"*.
4. Sem fontes restantes, diga que a destilação está completa e que, daqui em diante, o bloco no `AGENTS.md` guia a consulta e a atualização do vault.

## Erros comuns

- Ler o repositório inteiro para definir status: abra só o que a fonte cita.
- Marcar `implementado` sem ter visto o código.
- Copiar parágrafos da fonte em vez de destilar.
- Criar nota sem atualizar o índice do módulo e o Mapa das fontes: a próxima rodada destila de novo o que já foi feito.
- Rodada grande demais: o contexto acaba no meio e deixa os mapas inconsistentes.
- Apagar linha do Mapa das fontes.
