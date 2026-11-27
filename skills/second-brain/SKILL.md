---
name: second-brain
description: Use quando o usuário pedir para criar ou instalar o second brain, o vault Obsidian ou a árvore de conhecimento de um projeto, para fazer o AGENTS.md consultar um vault antes do código, ou para destilar docs/, wiki/, READMEs e ADRs em notas — inclusive continuar a destilação de um vault 2_brain* existente.
---

# second-brain

Instala um second brain num repositório e destila nele o conhecimento de `docs/`, `wiki/`, READMEs e ADRs. Duas fases:

1. **Instalação** (passos 0–6, uma vez por repositório): vault Obsidian versionado, `.gitignore` e bloco no `AGENTS.md`. Só estrutura, com módulos `pendente`.
2. **Destilação em rodadas** (passo 7): as fontes viram notas curtas, com `status:` conferido no código. Retomável: se o vault já existe, a skill vai direto para cá e continua de onde parou.

A consulta e a atualização do vault no dia a dia não passam por esta skill. Quem manda o agente consultar o vault antes do código é o bloco no `AGENTS.md`, que os agentes leem a cada sessão. Por isso a skill **só acrescenta** esse bloco ao `AGENTS.md`: nunca apaga, substitui ou reescreve o que já está lá.

Todos os textos prontos estão em `assets/` (relativo a esta pasta). Copie-os literalmente e troque só os `{{PLACEHOLDERS}}`. Nunca reescreva o texto de um template.

## Passo 0 — Pré-checagem

1. Raiz do repo: `git rev-parse --show-toplevel`. Fora de um repo git, pergunte se segue no diretório atual; nesse caso pule o passo 4.
2. Se existir pasta `2_brain*/` na raiz, **não reinstale nada**: não recrie nem sobrescreva arquivos do vault, do `.gitignore` ou do `AGENTS.md`. Diga "Já existe `<pasta>/`; vou continuar a destilação." e vá direto ao passo 7.

## Passo 1 — Inspecionar e propor

Olhe só nomes: diretórios de topo, `apps/`, `packages/`, `services/`, `src/`, manifests, README, `docs/`. **Não leia código.**

Proponha e peça confirmação de:

- **Nome legível** do projeto (`{{PROJETO}}`): H1 do README ou nome no manifest; sem eles, o basename da raiz.
- **Slug**: basename da raiz, minúsculo, sem acento, separadores como `_`. Nome sugerido do vault: `2_brain_<slug>`. É só sugestão: o usuário pode escolher outro nome, desde que comece com `2_brain`, que é o prefixo detectado no passo 0. Se o basename for genérico (`app`, `src`, `t1`), diga isso e sugira um slug a partir do nome legível; o usuário decide.
- **Módulos**: `01-Arquitetura` e `02-Dominio` sempre, mais até 10 de domínio inferidos (`03-...`). Nome `NN-Nome` em ASCII, sem acento. Por domínio, nunca por camada: sem `Backend/` ou `Frontend/`.
- **Propósito** (`{{PROPOSITO}}`) de cada módulo: uma frase. Para os fixos: Arquitetura — "Como o sistema está organizado e por quê." Domínio — "Os conceitos centrais do negócio e como se relacionam." Para os inferidos, só o que o nome da pasta garante, sem afirmar comportamento: "Notas sobre `apps/pedidos/`."

## Passo 2 — Plano e confirmação única

Mostre tudo antes de escrever: árvore de arquivos a criar, linhas novas do `.gitignore`, bloco do `AGENTS.md` com o diff da inserção ou da troca. Peça **uma** confirmação.

## Passo 3 — Escrever o vault

Placeholders: `{{VAULT}}` (nome do vault confirmado no passo 1), `{{PROJETO}}`, `{{DATA}}` (AAAA-MM-DD de hoje), `{{NN_NOME}}` (nome da pasta do módulo), `{{PROPOSITO}}`, `{{TAG}}`, `{{TABELA_PASTAS}}`, `{{TABELA_MODULOS}}`, `{{LINHAS_FONTES}}`. Todo `{{...}}` deve sumir: ao final, nenhum pode restar em arquivo criado.

Ordem fixa: vault → `.gitignore` → `AGENTS.md`. As edições em arquivos compartilhados vêm por último, para que uma falha deixe só um vault apagável.

| Destino em `<vault>/` | Template |
|---|---|
| `.obsidian/app.json`, `appearance.json`, `core-plugins.json` | `assets/obsidian/` (cópia) |
| `.obsidian/graph.json` | `assets/obsidian/graph.json`, preenchendo `colorGroups` |
| `_assets/.gitkeep` | arquivo vazio |
| `00-Mapa/00-Mapa.md`, `Mapa do Conhecimento.md`, `Mapa das fontes.md`, `Glossário.md`, `Convenções do vault.md` | `assets/vault/` |
| `Bem-vindo.md` | `assets/vault/Bem-vindo.md` |
| `NN-Nome/NN-Nome.md` por módulo | `assets/vault/modulo-indice.md` |

- `{{TABELA_PASTAS}}` (Bem-vindo), nesta ordem: `| \`00-Mapa/\` | Índice geral, glossário, convenções e mapa das fontes |`, uma linha `| \`NN-Nome/\` | propósito |` por módulo, e `| \`_assets/\` | Diagramas — **binários, não notas** |`.
- `{{TABELA_MODULOS}}` (Mapa do Conhecimento): `| [[NN-Nome]] | propósito |` por módulo.
- `{{TAG}}` do índice: nome do módulo, minúsculo, em kebab-case, sem número nem acento (`05-Notas-Fiscais` → `notas-fiscais`).
- `graph.json`: grave com indentação de 2 espaços. `colorGroups`: um grupo por pasta, `{"query":"path:NN-Nome","color":{"a":1,"rgb":N}}`. `00-Mapa` = 16777215; módulos, na ordem, ciclam por 5431378, 4239306, 14701138, 5099519, 3055316, 15843935, 12093695, 9019903, 16750592, 10851452, 15277667, 16007990.
- **Mapa das fontes** (`{{LINHAS_FONTES}}`): rode `git ls-files --cached --others --exclude-standard` (fora de um repo git, use `find` ignorando `.git`, `node_modules`, `venv` e `.venv`) e mantenha as **fontes**: `.md` sob `docs/` e sob `wiki/`; `.md` em qualquer diretório chamado `adr` ou `adrs`, inclusive na raiz; e arquivos `README*` em qualquer nível. Exclua o próprio vault. Uma linha por arquivo, ordenada pelo caminho completo em ordem de bytes: `| \`caminho\` | pendente | — |`. Sem nenhum, deixe só o cabeçalho e remova a linha do placeholder. Na instalação, nunca marque `fonte-viva` nem outro estado: os estados mudam na destilação.

## Passo 4 — `.gitignore`

Das linhas de `assets/gitignore-lines.txt`, com `{{VAULT}}` já trocado, acrescente ao fim só as que ainda não existem (compare a linha inteira). Inclua o comentário só se alguma linha entrou. Sem marcadores. Se o arquivo não terminar em quebra de linha, acrescente uma antes; se não existir, crie. Não toque em pastas de ferramentas de agente.

## Passo 5 — `AGENTS.md`

O bloco é a instrução que faz os agentes usarem o vault. Ele é **acrescentado**: o conteúdo que já existe no `AGENTS.md` fica intacto, sem ser apagado, reescrito nem reordenado. Não crie nem edite outros arquivos de instrução de agente.

Use `assets/agents-block.md` com `{{VAULT}}` trocado.

- Arquivo inexistente: crie com `# Project context protocol`, linha em branco, bloco.
- Já tem um par de marcadores `<!-- second-brain:start -->` … `<!-- second-brain:end -->` (sobra de uma instalação cujo vault foi apagado): troque só esse trecho, marcadores inclusive, pelo bloco novo. Não insira outro. Se os marcadores estiverem duplicados ou fora de ordem, **avise e não altere**.
- Já tem seção equivalente sem marcadores (título `Second brain` ou o caminho `2_brain`): **avise e não insira**, para não duplicar.
- Nos demais casos: insira o bloco logo após o primeiro H1 (ou no topo, se não houver H1), com uma linha em branco antes e outra depois.

## Passo 6 — Relatório

Liste cada arquivo criado ou alterado, as linhas que entraram no `.gitignore`, quantas fontes foram semeadas e o que aconteceu com o bloco do `AGENTS.md`: inserido, trocado ou não inserido, e por quê. Diga que a instalação acabou e que o bloco no `AGENTS.md` já faz os agentes consultarem o vault. Então ofereça começar a primeira rodada de destilação (passo 7). Se o usuário preferir parar, diga a frase para retomar: *"continue a destilação do second brain"*.

## Passo 7 — Destilar em rodadas

Leia `references/destilar.md` (relativo a esta pasta) e siga-o. Ele cobre: atualizar a lista de fontes com documentos novos, montar uma rodada pequena, escrever as notas, conferir o `status:` no código citado, atualizar os mapas e fechar a rodada num estado em que dá para parar e retomar.

## Erros comuns

- Ler código para propor módulos: a inspeção é só de nomes.
- Reinstalar ou sobrescrever arquivos num vault existente: com vault presente, a skill vai direto à destilação.
- Reescrever o texto de um template em vez de copiá-lo.
- Marcar `fonte-viva` ou `destilado` no Mapa das fontes durante a instalação: tudo nasce `pendente`.
- Editar `.gitignore` ou `AGENTS.md` antes de o vault estar completo.
- Apagar, substituir ou reescrever o conteúdo existente do `AGENTS.md`: a skill só acrescenta o bloco.
- Inserir um segundo bloco quando os marcadores já existem: troque o trecho entre eles.
- Escrever nota de conteúdo durante a instalação: conteúdo só no passo 7, com `fonte:` e status conferido.
- Usar a skill para consultar o vault no dia a dia: isso é guiado pelo bloco no `AGENTS.md`.
