# second-brain

Uma skill que cria o **second brain de um projeto** e o preenche: um vault Obsidian versionado junto ao código, com mapas, convenções e módulos por domínio, onde a documentação que já existe em `docs/`, `wiki/`, READMEs e ADRs é destilada em notas curtas e ligadas.

O nome da skill é `second-brain`. O nome sugerido para o vault é `2_brain_<slug>`, mas é só uma sugestão: qualquer nome que comece com `2_brain` funciona, porque é por esse prefixo que a skill reconhece um vault já instalado.

## Benefícios

- **Conhecimento em grafo, sem pesar no projeto.** As notas são ligadas por wikilinks e formam um grafo: mapas no centro, módulos em volta, cada nota ligada às vizinhas. Tudo isso é uma pasta de Markdown versionada com o código, sem dependência, banco, servidor ou build. Aberta no Obsidian, a pasta mostra o grafo com uma cor por módulo; links vermelhos são as notas que ainda faltam escrever.
- **Contexto curto para o agente.** Em vez de varrer o repositório, o agente percorre o grafo: abre o mapa, segue os links até o módulo do assunto e lê só as notas curtas (2–5 KB) que apontam o arquivo exato. Lê menos e acerta mais.
- **Aproveita a wiki que já existe.** A documentação em `docs/` e `wiki/` na raiz do projeto, os READMEs e os ADRs entram no Mapa das fontes e são destilados pela própria skill. Nada é copiado: as notas citam a fonte pelo caminho, então não há duas versões divergindo.
- **Mostra o que está feito e o que não está.** Cada nota traz um `status:` — `implementado`, `parcialmente-implementado`, `planejado`, `aberto`, `resolvido`, `superado` —, conferido no código que o documento cita. O agente sabe se aquilo já existe, se ainda é intenção ou se foi revertido. O Mapa das fontes mostra quais documentos já foram destilados e quais ainda não.
- **Compartilhado com a equipe.** O vault está no git, então cada pessoa recebe o mesmo conhecimento a cada `pull`, e quem entra no projeto começa pelo mapa em vez de pedir explicação. Só o estado de interface de cada um (abas abertas, favoritos, lixeira) fica fora, no `.gitignore`.
- **Cada PR conta o que mudou no conhecimento.** Todo pull request ou merge descreve as notas do vault criadas ou atualizadas, ou diz "sem mudança no vault". A revisão do código passa a revisar também o conhecimento, e o histórico do vault acompanha o do código. A regra entra no bloco do `AGENTS.md`, então os agentes já escrevem isso ao abrir PR.
- **Vale para qualquer agente.** A instrução fica no `AGENTS.md`, que os agentes leem a cada sessão.

### Exemplo

Pedido ao agente: *"Corrija o cálculo de frete no checkout."*

1. O `AGENTS.md` manda abrir o vault primeiro: `Mapa do Conhecimento` → módulo `04-Checkout`.
2. O índice do módulo aponta a nota `Frete — regras de cálculo.md`:

   ```yaml
   ---
   tags: [checkout, frete]
   tipo: referencia
   status: parcialmente-implementado
   fonte: docs/checkout.md, src/checkout/frete.py
   atualizado: 2026-08-07
   ---
   ```

3. A nota diz em poucas linhas o que vale hoje, o que ainda é plano (por exemplo, frete grátis por região) e onde o código está.
4. O agente lê só `src/checkout/frete.py` e o trecho de `docs/checkout.md`, faz a correção e atualiza a nota e o `status:` na mesma tarefa.
5. Na descrição do PR, lista a nota atualizada: *"Vault: atualizada `Frete — regras de cálculo` (arredondamento corrigido; frete grátis por região segue planejado)."*

Sem o vault, o mesmo pedido costuma começar com uma busca pelo repositório inteiro e com a leitura de documentos longos, alguns já desatualizados.

## Como funciona

A skill trabalha em duas fases.

**1. Instalação** — uma vez por repositório. Propõe o nome do vault e os módulos, mostra tudo e pede uma confirmação antes de escrever. Cria:

- mapas de conhecimento, fontes e glossário, e as convenções de escrita;
- módulos de Arquitetura e Domínio, mais os propostos a partir dos nomes das pastas;
- configuração do Obsidian, com o grafo colorido por módulo, e as linhas do `.gitignore` para o estado de interface;
- o bloco no `AGENTS.md` que manda os agentes consultarem o vault antes do código.

Se o repositório já tem um `AGENTS.md`, ele **não é apagado nem substituído**. A skill só acrescenta o bloco, entre marcadores `<!-- second-brain:start -->` e `<!-- second-brain:end -->`, logo após o primeiro título. O resto do arquivo fica como estava.

**2. Destilação em rodadas** — logo em seguida, e retomável. A cada rodada, a skill:

1. acrescenta ao Mapa das fontes os documentos novos de `docs/`, `wiki/`, READMEs e ADRs;
2. escolhe um lote pequeno de fontes pendentes (até 5 arquivos ou cerca de 100 KB) e pede confirmação;
3. escreve as notas no módulo certo, só com o que a fonte diz;
4. abre apenas os arquivos de código que o documento cita para definir o `status:`;
5. atualiza o índice do módulo, o Mapa das fontes, o glossário e as portas de entrada;
6. sugere um commit da rodada e diz quantas fontes ainda faltam.

Projetos grandes não cabem numa sessão só. Para continuar depois, basta pedir *"continue a destilação do second brain"*: com o vault já presente, a skill não reinstala nada e retoma de onde parou.

**Depois disso**, o dia a dia não passa pela skill: o bloco no `AGENTS.md` faz os agentes consultarem o vault e atualizarem as notas junto com o código.

## Instalação

Baixe ou clone este repositório. A pasta instalável é [`skills/second-brain/`](skills/second-brain/): mantenha o `SKILL.md` e as pastas `assets/` e `references/` juntos.

Em agentes que reconhecem `~/.agents/skills/`, copie essa pasta para `~/.agents/skills/second-brain/`. No Linux ou macOS, a partir da raiz deste repositório:

```bash
mkdir -p "$HOME/.agents/skills"
if [ -e "$HOME/.agents/skills/second-brain" ]; then
  echo 'Já existe uma instalação. Faça uma cópia de segurança antes de substituí-la.'
else
  cp -R skills/second-brain "$HOME/.agents/skills/second-brain"
fi
```

Se o seu agente usar outro diretório de skills, copie a mesma pasta para o local indicado por ele. A descoberta e a invocação dependem do agente utilizado; consulte sua documentação.

## Uso

Abra o repositório que receberá o vault e peça ao agente:

> Use a skill second-brain para criar o vault de conhecimento deste projeto. Mostre o nome, os módulos e as alterações propostas antes de escrever.

Ao fim da instalação, a skill oferece começar a destilação. Para retomar em outra sessão:

> Continue a destilação do second brain.

O agente segue as instruções do [`SKILL.md`](skills/second-brain/SKILL.md) e, na destilação, de [`references/destilar.md`](skills/second-brain/references/destilar.md). Os templates em `assets/` são copiados literalmente, substituindo seus placeholders. Os placeholders no próprio repositório da skill são intencionais.

Abra a pasta do vault como um vault no Obsidian para navegar pelo grafo. Módulos ainda `pendente` não têm notas: neles, vá direto à fonte.

## Contribua por pull request

Correções, melhorias nos templates, documentação e relatos de uso são bem-vindos. Faça um fork, prepare sua alteração em uma branch e abra um pull request explicando o problema e como verificou a mudança.

Veja o [guia de contribuição](CONTRIBUTING.md) e os [créditos](CONTRIBUTORS.md). Contribuir por pull request não exige acesso de escrita ao repositório. Toda contribuição é revisada antes de ser incorporada.

## Validação

Com Python 3.11 ou superior, sem instalar dependências:

```bash
python3 scripts/validate.py
```

A checagem verifica a estrutura, os arquivos JSON e os placeholders dos templates. A integração contínua executa o mesmo comando em pull requests. Isso não substitui testar mudanças de comportamento com um agente em um repositório descartável.

## Autor

Criado por [Magnum Costa](https://github.com/magnumcosta).

## Licença

[MIT](LICENSE).
