---
titulo: "Desafio final: o ciclo colaborativo completo"
trilha: "github"
nivel: "avançado"
tempo_estimado: "45 minutos"
pre_requisitos: "Módulos 1 a 5 e a trilha de Git"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "25/12/2026"
---

# Desafio final: o ciclo colaborativo completo

Ao final, você percorre sozinho o fluxo oficial da Pi Júnior, da issue ao merge, e deixa o seu computador limpo no fim. Vem depois dos módulos 1 a 5 e de toda a trilha de Git; a próxima trilha é a de [Kanban](https://pijunior-trainee.github.io/trainee-kanban/), que mostra como organizar esse trabalho em equipe.

**Tempo:** cerca de 1h05, sem contar a nota e a entrega: 10 nesta página, 10 nas leituras indicadas e 45 no desafio.

## 1. O mapa

É o fluxo real de um projeto, em seis passos:

```mermaid
flowchart TB
    A[1: Base<br/>main atualizada] --> B[2: Branch<br/>com o número da issue]
    B --> C[3: Commits<br/>pequenos e sem segredos]
    C --> D[4: Push<br/>para o seu fork]
    D --> E[5: Pull Request<br/>com Closes]
    E --> F[6: Revisão, merge<br/>e limpeza]
    F -. próxima tarefa .-> A
```

| Passo | Comando ou ação | Onde rever |
|---|---|---|
| 1. Base | `git switch main` e `git pull`. Nunca comece de uma base desatualizada. | [módulo 2](modulo-02-sincronizacao.md) |
| 2. Branch | `git switch -c feat/<numero-issue>-<descricao>` | [módulo 3](modulo-03-gestao-de-tarefas.md) |
| 3. Commits | `git add` seletivo e `git commit`. Nada de segredos nem temporários. | [trilha de Git](https://pijunior-trainee.github.io/trainee-git/) |
| 4. Push | `git push -u origin <branch>` | [módulo 2](modulo-02-sincronizacao.md) |
| 5. Pull Request | Descrição completa, com `Closes #X` | [módulo 4](modulo-04-pull-requests.md) |
| 6. Revisão e limpeza | Revisão, merge, `git pull` na `main` e branches apagadas | [módulos 4](modulo-04-pull-requests.md) e [5](modulo-05-code-review-documentacao.md) |

**Rastreabilidade** é poder ir de uma linha de código ao commit, ao PR e à issue que pediu a mudança.

!!! info "Na Pi Júnior"
    Seja em scraping, em dashboards ou em agentes de IA, esse ciclo é o padrão da empresa. Quem entende o *porquê* de cada etapa não trava quando um `push` é recusado ou quando um colega atualiza a `main` no meio do dia.

**Para começar,** na pasta do seu fork, confira se está tudo limpo. A resposta deve ter *nothing to commit, working tree clean*:

```bash
git switch main && git status
```

**Leia:** a seção 5 de [GitHub: Colaboração e Code Review, na Pi lib](https://pijunior-ufmg.github.io/pi-lib/tools/github/#5-casos-de-uso-e-exemplos), o guia prático do primeiro Pull Request; e o [Fluxo do GitHub](https://docs.github.com/pt/get-started/using-github/github-flow), para revisar o ciclo de branches e PRs (10 min).

### Pronto para o desafio?

- [ ] Sei explicar de memória os seis passos e por que cada um existe.
- [ ] Sei o que fazer se o GitHub recusar o meu `push` com *fetch first*.
- [ ] Estou no terminal, na pasta do repositório, com a `main` limpa.

## 2. Desafio: o projeto bagunça

Um colega passou para você o `projeto-bagunca`, um programa em Python que lê as notas de uma turma, calcula a média e diz quem foi aprovado (média maior ou igual a 7). Ele funciona, mas está tudo misturado: código, teste, dados, rascunho, anotações pessoais e log. A sua missão é entregá-lo **organizado e funcionando**, passando pelo ciclo inteiro.

O ponto de partida está em `desafios/modulo-06/projeto-bagunca/`, na raiz do repositório.

!!! tip "Nunca programou em Python?"
    Tudo bem: o desafio é o fluxo, e não o código. Você vai rodar comandos prontos e corrigir dois **caminhos de arquivo** que quebram quando as pastas mudam. A pista 3 diz onde eles estão, e vale pedir ajuda pela [escada](../index.md#escada-de-ajuda).

**1. Veja funcionando.** Entre na pasta e rode, antes de mexer em qualquer coisa:

```bash
python3 calcular_aprovacao.py
python3 -m unittest discover
```

**2. Planeje.** No seu fork, abra uma issue detalhada propondo a organização e ponha o cartão no seu quadro.

**3. Prepare a base.** Atualize a `main` com o `upstream` e crie uma branch com o número da issue.

**4. Organize.** Copie a pasta para `entregas/<seu-nome>/github/modulo-06/projeto-organizado/` e deixe-a assim:

| Você recebe | Você entrega |
|---|---|
| `calcular_aprovacao.py` | `src/calcular_aprovacao.py` |
| `test_calculo.py` | `tests/test_calculo.py` |
| `notas.csv` | `data/notas.csv` |
| `README.md` | `README.md`, com a estrutura e os comandos novos |
| (não existe) | `.gitignore`, que bloqueia `.env`, `*.log` e `__pycache__/` |
| `anotacoes_pessoais.txt`, `rascunho_calculo.py`, `saida.log` | Você decide: é projeto ou é lixo? |

O critério: se o arquivo não ajuda quem vai trabalhar no projeto depois de você, ele não entra. Rascunhos, anotações pessoais, logs e temporários não vão para o GitHub.

**5. Faça funcionar de novo,** a partir da raiz do `projeto-organizado`, com estes dois comandos:

```bash
python3 src/calcular_aprovacao.py
python3 -m unittest discover -s tests
```

Mover arquivos quebra caminhos e importações. Achar e corrigir isso faz parte do desafio. O erro assusta pelo tamanho, mas quase tudo se resolve com duas linhas:

![Terminal: erro do Python com a última linha marcada, que diz que o arquivo notas.csv não foi encontrado](../assets/github/gh-21-caminho-quebrado.png)

**6. Confira com o verificador,** na raiz do repositório. Ele diz exatamente o que falta:

```bash
python3 desafios/modulo-06/verificar_entrega.py entregas/<seu-nome>/github/modulo-06/projeto-organizado
```

![Terminal: o verificador lista os problemas que ainda faltam resolver](../assets/github/gh-19-verificador.png)

**7. Abra o PR no seu fork,** com `Closes #...`, explicando como conferir o resultado, e peça a revisão do seu parceiro. Ajuste o que ele pedir e revise o PR dele.

**8. Junte e limpe.** Depois do merge, atualize a sua `main` e apague a branch.

**Regras**

- Tudo rastreável: issue → branch com o número → PR com `Closes #numero` → merge → issue fechada sozinha. Os três vivem no seu fork.
- **Pelo menos 3 commits** em etapas lógicas, como pastas, correção de caminhos, limpeza e `.gitignore`. Um commit único com tudo não será aceito.
- O PR altera **somente** arquivos dentro de `entregas/<seu-nome>/github/modulo-06/`.
- Arquivos sensíveis ou de teste, como o `.env` falso, não podem aparecer no PR.
- No fim, o `git branch` lista só a `main`, e o `projeto-organizado` está nela depois do `git pull`.

**Tempo sugerido:** 45 min. Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"
    Comece no site, pela issue e pelo quadro, antes de qualquer `git switch -c`. Depois de copiar o projeto, rode os dois comandos na cópia **antes de mexer**: assim você sabe o que precisa voltar a funcionar no fim.

??? tip "Pista 2: um conceito útil"
    Para testar o `.gitignore`, crie um `.env` com um valor falso na raiz do `projeto-organizado` e rode `git check-ignore -v .env`. Se nada aparecer, ele **não** está ignorado. Rode o verificador várias vezes e, antes do `git push`, revise com `git status` e `git diff --staged`.

??? tip "Pista 3: um ponto de atenção"
    Dois lugares param de funcionar depois da mudança: o caminho que o `calcular_aprovacao.py` usa para ler o `notas.csv`, e o caminho que o teste usa para achar o código (procure `TODO(organizacao)` no `test_calculo.py`).

    Depois do merge no site, você ainda está na branch antiga. Rode `git switch main`, `git pull origin main` e `git branch -d <branch>`.

## 3. Pergunta de pesquisa

Você enviou uma **chave de API** para o GitHub e só percebeu depois de abrir o PR. Por que apagar a linha em um novo commit **não resolve**, e quais são as duas ações obrigatórias e imediatas? Vazar uma credencial é o incidente mais grave em projetos de tecnologia, e agir rápido protege a Pi Júnior e os clientes. Responda em 3 a 6 linhas na nota, com as fontes e, se puder, como testou ou simulou a prevenção. Para buscar: *vazamento chave api github o que fazer*, *removing sensitive data from a repository github*, *revogar token vazado*.

## 4. Entrega

A entrega vai em `entregas/<seu-nome>/github/modulo-06/`, com a nota em `docs/nota-m06.md`, a pasta `projeto-organizado/` e, em `entregaveis/`:

- `links.md`: links da issue, do seu PR e da sua revisão no PR do parceiro, todos nos forks;
- `verificador.txt`: saída do verificador, com `RESULTADO: projeto organizado corretamente.`

O projeto organizado já está na `main` do seu fork. Para levá-lo à branch de entrega, criada a partir do repositório oficial:

```bash
git fetch upstream
git switch -c feat/github-m06-<seu-nome> upstream/main
git restore --source main -- entregas/<seu-nome>/github/modulo-06
```

Título do PR, modelo da nota e critérios estão em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Um exemplo do que contar na nota: "o programa parou de funcionar depois que mudei as pastas; a última linha do erro dizia qual arquivo ele não achava".

- [ ] A issue, no meu fork, foi **fechada** sozinha pelo merge do PR.
- [ ] O verificador termina com `RESULTADO: projeto organizado corretamente.`
- [ ] O `projeto-organizado` está na `main` do meu fork, sem `.env`, rascunhos, anotações ou logs.
- [ ] O PR alterou só a minha pasta de entrega e tem pelo menos 3 commits.
- [ ] Revisei o PR de um parceiro.
- [ ] O meu computador está limpo: o `git branch` lista só a `main` antes de eu criar a branch de entrega.
