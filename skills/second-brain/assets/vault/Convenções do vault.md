---
tags: [moc, processo, convencao]
tipo: procedimento
status: em-uso
atualizado: {{DATA}}
---

# Convenções do vault

As regras que mantêm este cofre útil conforme cresce. Vieram de um vault de
referência e valem como ponto de partida: edite à vontade, mas registre aqui o
que mudar.

## Estrutura

- Pastas `NN-Nome` com dois dígitos, organizadas **por domínio, não por camada de
  código**. Não existe pasta `Backend/` ou `Frontend/`.
- Cada pasta `NN-Nome/` contém uma nota homônima `NN-Nome.md` que é seu índice.
  Isso faz `[[02-Dominio]]` linkar direto para o índice do módulo.
- Sub-pasta só quando o módulo tem mais de um assunto real. Sub-pasta com uma
  nota só é ruído.
- Módulo ainda sem conteúdo existe com o índice, `status: pendente` e um callout
  `> [!info] Módulo pendente`. O esqueleto vem antes do conteúdo.
- O cofre é versionado no git e compartilhado com a equipe. Só o estado de UI
  de cada pessoa fica fora: `workspace.json`, `workspace-mobile.json`,
  `workspaces.json`, `bookmarks.json`, `cache`, `.trash/` e `.DS_Store`.

## Nomes de arquivo

Título em português natural, com acentos e travessões: `Checkout — ciclo de
vida.md`. Sem prefixo de data, sem slug, sem ID. O nome do arquivo **é** o
wikilink.

Post-mortem tem nome do mecanismo, não do ticket: `O checkout duplicava
cobrança.md`, não `PROJ-158.md`.

## Frontmatter

```yaml
---
tags: [modulo, assunto]        # 1ª tag = módulo; kebab-case, sem acento
tipo: referencia               # lista fechada, ver abaixo
status: implementado           # exceto em tipo entrada/mapa/indice
fonte: docs/ARCHITECTURE.md, src/pedidos/models.py
atualizado: 2026-08-07
---
```

**`tipo`** — `entrada`, `mapa`, `indice`, `referencia`, `sintese`, `decisao`,
`alerta`, `procedimento`, `post-mortem`, `historico`, `processo`.

**`status`** — é um contrato de confiabilidade com quem lê, não decoração:

| valor | significado |
|---|---|
| `implementado` | O código faz isso hoje. Confie. |
| `producao` | Implementado **e** rodando em produção, com contrato externo. |
| `parcialmente-implementado` | Parte existe, parte é intenção. Verifique. |
| `planejado` | Intenção. Não presuma que existe. |
| `aberto` | Divergência ou risco conhecido, sem resolução. |
| `resolvido` | Foi problema, foi corrigido. Mantido pela lição. |
| `superado` | Decisão revertida ou substituída. Leia como história. |
| `em-uso` | Procedimento vigente. |
| `populado` | Índice/agregador com conteúdo real. |
| `pendente` | Módulo declarado, ainda sem notas. |

Opcionais: `resolvido-em`, `kan`, `superado-por`, `severidade`.

## Escrita

- Nota curta: 2–5 KB. Passou disso, provavelmente são duas notas.
- Densamente ligada: ~7 wikilinks por nota, sempre terminando em `##
  Relacionado`.
- Callouts como sinal semântico, com **título que é uma afirmação completa**:
  `> [!warning] O webhook não valida assinatura, só um token no header` — não
  `> [!warning] Atenção`.
- Link para nota inexistente é **backlog intencional**, não erro. Aparece
  vermelho no grafo e sinaliza o que falta escrever.
- Templates de cada módulo são **prosa normativa dentro do índice**, na seção
  "Como escrever aqui". Não há pasta `_templates/`.

## Links

Wikilink para tudo que é interno. Link markdown **só** para URL externa —
como um ticket no Jira. Caminho de arquivo do repositório nunca é link: vai em
código inline, `src/pedidos/gateway.py:88`.

## `_assets/` e a regra da não-cópia

> [!important] Markdown do repositório nunca é copiado para cá
> `_assets/` guarda **somente binários**. Todo documento do repositório é
> referenciado pelo campo `fonte:` e citado em prosa pelo caminho relativo à raiz
> do repo.

Três razões:

1. **Cópia deriva.** Duas versões do mesmo documento divergem sem que nada avise.
2. **Symlink polui o índice.** O Obsidian no Linux segue o symlink e indexa o
   alvo: dezenas de arquivos de `docs/` entrariam no grafo, na busca e no painel
   de backlinks, afogando as notas destiladas.
3. **Mesmo repositório.** O cofre e os documentos moram juntos, então um caminho
   relativo está sempre correto por construção.

## Nenhuma nota é gerada por script

As notas são escritas por pessoas ou por agentes que seguem estas convenções —
inclusive a skill `second-brain`, que destila as fontes em rodadas, conferindo
o `status:` no código citado. Script não escreve nota.

A exceção mecânica é o esqueleto: a skill criou as pastas de módulo e os índices
pendentes, e mantém no [[Mapa das fontes]] a lista de caminhos de arquivo,
acrescentando os documentos novos a cada rodada. São **fatos mecânicos** —
nomes de pasta e caminhos —, nunca interpretação. A lista fica entre os
marcadores HTML `<!-- second-brain:fontes:start -->` e
`<!-- second-brain:fontes:end -->`.

Qualquer outro fato datado mecânico — sha de commit, número de PR — só pode ser
gerado se também ficar entre marcadores HTML explícitos e se esta seção for
atualizada para registrar a exceção.

> [!warning] A exceção vale para fato mecânico, nunca para interpretação
> Análise — o que o histórico revela sobre o processo, por que uma decisão foi
> revertida — continua manual, porque é ali que está o conhecimento.

## Manutenção

Ao editar uma nota, atualize `atualizado:`. Ao descobrir que uma nota virou
mentira, mude o `status:` **antes** de mudar o texto — o status errado é mais
perigoso que o texto desatualizado.

[[Mapa das fontes]] registra quais documentos já foram destilados. Ao escrever
nota nova, atualize a linha correspondente lá.

Todo pull request ou merge descreve o que mudou no cofre: as notas criadas ou
atualizadas, ou "sem mudança no vault" quando nenhuma nota foi afetada. Assim a
revisão do código também revisa o conhecimento, e o histórico do cofre
acompanha o do código.

## Relacionado

- [[Bem-vindo]]
- [[Mapa do Conhecimento]]
- [[Mapa das fontes]]
- [[Glossário]]
