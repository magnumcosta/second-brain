# Second Brain

Glossário de quem mantém a skill `second-brain`. Define os termos usados no `SKILL.md`, nos templates e na documentação, para que todos tenham o mesmo sentido. Não faz parte da pasta instalável: o agente que usa a skill não lê este arquivo.

A skill é agnóstica de projeto. Instala um second brain em qualquer repositório — um vault Obsidian versionado mais o protocolo no `AGENTS.md` que manda o agente consultá-lo antes do código — e destila nele, em rodadas, o conhecimento de `docs/`, `wiki/`, READMEs e ADRs.

## Language

**Second brain**:
O vault mais o protocolo no `AGENTS.md` que manda o agente consultá-lo antes de procurar no código.
_Avoid_: base de conhecimento, wiki, knowledge base

**Vault**:
A pasta na raiz do repositório cujo nome começa com `2_brain`, aberta como cofre no Obsidian e versionada no git. O nome sugerido é `2_brain_<slug>`; o prefixo `2_brain` é obrigatório, porque é por ele que a skill detecta um vault existente.
_Avoid_: cofre (só em prosa), pasta do brain

**Árvore de conhecimento**:
A estrutura que a skill cria dentro do vault: `00-Mapa/`, as pastas de módulo `NN-Nome/` com seus índices e os mapas. Não inclui notas de conteúdo.
_Avoid_: hierarquia, estrutura de pastas

**Esqueleto**:
A árvore de conhecimento com todos os módulos em `status: pendente`.
_Avoid_: scaffold, template do vault

**Módulo**:
Uma pasta `NN-Nome/` do vault, organizada por domínio e não por camada de código, com uma nota-índice homônima.
_Avoid_: seção, categoria, pasta temática

**Mapa**:
Uma das duas notas de navegação do vault: o Mapa do Conhecimento (índice geral dos módulos) ou o Mapa das fontes (cobertura de `docs/` e demais fontes).
_Avoid_: MOC solto, índice geral

**Fonte**:
Um arquivo do repositório (documento, ADR, README) do qual uma nota é ou será destilada, citado em caminho relativo à raiz do repo. Nunca é copiado para o vault.
_Avoid_: origem, referência

**Status**:
Contrato de confiabilidade no frontmatter de uma nota, de lista fechada em português (`implementado`, `pendente`, `superado`...). Os valores nunca são traduzidos, porque a destilação e o bloco os leem.
_Avoid_: estado, situação

**Bloco**:
O trecho do `AGENTS.md` entre os marcadores `<!-- second-brain:start -->` e `<!-- second-brain:end -->`. É a instrução de uso do vault que os agentes leem a cada sessão. A skill o acrescenta na instalação sem tocar no resto do arquivo; se os marcadores já existem, troca só o trecho entre eles.
_Avoid_: seção do protocolo, snippet

**Instalar**:
A primeira fase da skill: criar o esqueleto, o gitignore e o bloco num repositório que ainda não tem vault. Acontece uma vez. Se o vault já existe, a skill não reinstala nada e vai direto à destilação.
_Avoid_: init, setup, bootstrap, completar

**Destilar**:
A segunda fase da skill: ler uma fonte e escrever dela notas curtas e ligadas, só com o que a fonte diz, com o `status:` conferido no código que ela cita.
_Avoid_: resumir, importar, migrar docs

**Rodada**:
Uma unidade da destilação: um lote pequeno de fontes (até 5 arquivos ou cerca de 100 KB), destilado e registrado nos mapas. Termina com o vault consistente, para que se possa parar e retomar.
_Avoid_: lote (só em prosa), etapa, iteração

**Uso diário**:
Consultar e atualizar o vault durante o trabalho normal. Não passa pela skill: é guiado pelo bloco no `AGENTS.md`.
_Avoid_: manutenção pela skill
