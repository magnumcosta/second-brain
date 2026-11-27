---
tags: [moc, processo, cobertura]
tipo: indice
status: populado
atualizado: {{DATA}}
---

# Mapa das fontes

Quais documentos do repositório já foram destilados em notas deste cofre. Serve
para saber o que **não** foi lido — a lacuna é mais útil que a cobertura.

Estados:

| estado | significado |
|---|---|
| `destilado` | O conteúdo relevante virou nota. Ler o original é opcional. |
| `parcial` | Parte virou nota. O original ainda tem conteúdo não coberto. |
| `pendente` | Ninguém leu para cá ainda. |
| `superado` | O documento descreve um arranjo que não vale mais. |
| `fonte-viva` | Muda com frequência; a nota resume, o original manda. |

> [!important] A tabela registra leitura, não qualidade
> Um documento `destilado` pode continuar errado. Quem diz se a informação vale é
> o `status:` da nota que o destilou, não esta tabela.

## Fontes

A lista abaixo é mantida pela skill `second-brain`: semeada na criação do cofre
e completada a cada rodada de destilação com os documentos novos de `docs/`,
`wiki/`, READMEs e ADRs. Todo arquivo entra `pendente`; o estado muda quando
alguém — pessoa ou agente — o destila. Ver [[Convenções do vault]] sobre os
marcadores.

<!-- second-brain:fontes:start -->
| Documento | Estado | Nota principal |
|---|---|---|
{{LINHAS_FONTES}}
<!-- second-brain:fontes:end -->

## Relacionado

- [[00-Mapa]]
- [[Convenções do vault]]
- [[Mapa do Conhecimento]]
