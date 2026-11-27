---
tags: [entrada]
tipo: entrada
atualizado: {{DATA}}
---

# Base de Conhecimento — {{PROJETO}}

👉 **Comece por [[Mapa do Conhecimento]]**

Este cofre destila a documentação e o código de {{PROJETO}} em notas curtas e
ligadas entre si. Ele **não substitui** a fonte: aponta para lá. O que ele
acrescenta é o que um documento longo não consegue guardar: por que uma decisão
foi tomada, o que já foi revertido, e onde a documentação e o código discordam.

## Estrutura

| Pasta | Conteúdo |
|-------|----------|
{{TABELA_PASTAS}}

## Como ler

O campo `status:` no frontmatter é um contrato de confiabilidade:

- `implementado` / `producao` → descreve o sistema **como ele é**
- `parcialmente-implementado` → parte é intenção; confirme no código
- `planejado` → intenção; não presuma que existe
- `aberto` → divergência conhecida, ainda sem resolução
- `superado` → decisão revertida; leia como história, não como estado
- `pendente` → módulo declarado, sem notas; vá direto à fonte

O campo `fonte:` aponta o arquivo de origem no repositório, sempre em caminho
relativo à raiz. Markdown do repo **nunca é copiado** para cá — ver
[[Convenções do vault]].

> [!info] O cofre acabou de ser criado e ainda não tem notas de conteúdo
> Todos os módulos estão `pendente`. Links vermelhos no grafo são backlog
> declarado, não erro.

## Estado

**Esqueleto** — pastas de módulo, mapas e convenções criados. Cobertura das
fontes rastreada em [[Mapa das fontes]].
