---
titulo: "Tarefas: issues e quadro"
trilha: "github"
nivel: "iniciante"
tempo_estimado: "25 minutos"
pre_requisitos: "[Módulo 2](modulo-02-sincronizacao.md)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "25/12/2026"
---

# Tarefas: issues e quadro

Ao final, você escreve issues claras, acompanha o trabalho em um quadro do GitHub Projects e liga cada branch à tarefa que a originou. Vem depois de [Sincronização](modulo-02-sincronizacao.md); o próximo é [Pull Requests](modulo-04-pull-requests.md).

**Tempo:** cerca de 50 min, sem contar a nota e a entrega: 5 nesta página, 25 nas leituras indicadas e 20 no desafio.

## 1. O mapa

Antes de abrir o editor, o time combina *o que* será feito e *por quem*. Cada tarefa vira uma **issue**, com um número único, e esse número acompanha o trabalho até o fim:

```mermaid
flowchart TB
    I[Issue 12<br/>o que fazer e por quê] --> B[Branch<br/>fix/12-erro-paginacao]
    B --> P[Pull Request<br/>com Closes #12]
    P --> M[Merge]
    M --> F[A issue 12 se<br/>fecha sozinha]
```

| Termo | O que é |
|---|---|
| Issue | O registro de uma tarefa, bug, melhoria ou dúvida, com um número, como `#12`. |
| *Assignee* | A pessoa responsável por aquela issue. |
| *Label* | Etiqueta colorida com o tipo da tarefa, como `bug`, `enhancement` ou `documentation`. |
| GitHub Projects | Um quadro em colunas (*A fazer*, *Em andamento*, *Em revisão*, *Concluído*) onde as issues andam conforme o trabalho avança. |

**Uma boa issue tem:** título específico, contexto ou problema, comportamento esperado e passos para reproduzir ou conferir. O mesmo pedido, antes e depois:

| Parte | Vaga | Clara |
|---|---|---|
| Título | "o site não funciona" | "Coleta para na página 2 da listagem de imóveis" |
| Contexto | (vazio) | "O robô lê 20 anúncios e termina sem erro. A listagem tem 9 páginas." |
| Esperado | "arrumar" | "Ler as 9 páginas e salvar todos os anúncios." |
| Como conferir | (vazio) | "1. Rodar a coleta. 2. Contar as linhas do CSV. 3. Comparar com o total do site." |

!!! info "Na Pi Júnior"
    Em dashboards e scraping, os pedidos do cliente mudam e bugs aparecem. Sem issues bem escritas, ninguém sabe *por que* uma linha foi alterada meses atrás. E o quadro mostra à gerência e à diretoria onde o trabalho está parando. O método por trás dele (limite de tarefas, gargalos, sprints) é assunto da trilha de [Kanban](https://pijunior-trainee.github.io/trainee-kanban/), a próxima; aqui basta criar o quadro e mover cartões.

## 2. Na prática

**Ligue as issues no seu fork.** Em um fork, elas vêm desativadas. Abra **Settings → General**, desça até **Features** e marque **Issues** e **Projects**:

![Seção Features das configurações do repositório com a caixa Issues marcada](../assets/github/gh-09-habilitar-issues.png)

**Crie o seu quadro.** Ele fica no seu perfil:

![Perfil do GitHub com a aba Projects e o botão New project](../assets/github/quadro-01-novo-projeto.png)

![Janela Create project com a opção Board marcada](../assets/github/quadro-02-modelo-board.png)

![Formulário do quadro: nome, caixa de importar desmarcada e botão Create project](../assets/github/quadro-03-criar-projeto.png)

As colunas *Todo*, *In Progress* e *Done* bastam para este módulo. Guarde o quadro: você vai usá-lo de novo na trilha de Kanban.

**Crie uma issue** na aba **Issues** do seu fork, em **New issue**:

![Formulário de nova issue: título específico e descrição com contexto, resultado esperado e como conferir](../assets/github/gh-10-criar-issue.png)

**Preencha a lateral** com responsável, etiqueta e quadro, e clique em **Create**:

![Lateral da issue com Assignees, Labels e Projects marcados](../assets/github/gh-11-lateral-issue.png)

**Mova o cartão** quando o trabalho andar:

![Menu de um cartão do quadro com a opção Move to column](../assets/github/quadro-11-mover-cartao.png)

**Leia:** a seção 1 e o Template 1 (descrição de issue) de [GitHub: Colaboração e Code Review, na Pi lib](https://pijunior-ufmg.github.io/pi-lib/tools/github/#gestao-de-tarefas-e-revisao-de-codigo); [Sobre issues](https://docs.github.com/pt/issues/tracking-your-work-with-issues/about-issues), para o ciclo de vida, responsáveis e etiquetas (10 min); e [Sobre o GitHub Projects](https://docs.github.com/pt/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects), para ligar issues ao quadro (12 min).

### Pronto para o desafio?

- [ ] Consigo transformar uma reclamação vaga ("o site não funciona") em uma issue detalhada.
- [ ] Sei definir o responsável e a etiqueta de uma tarefa.
- [ ] Entendo a relação entre o número da issue e o nome da branch.

## 3. Desafio: a seção de participantes

A liderança técnica percebeu que o `README.md` do seu fork ainda tem a descrição genérica e precisa de uma seção com os membros da turma.

1. Crie uma **issue no seu fork** pedindo a seção de participantes, com o seu nome na proposta. Escreva em Markdown, com subtítulos (`##`) para o objetivo e o resultado esperado, e uma lista **numerada** de como conferir a alteração.
2. Atribua a issue a você e escolha uma etiqueta adequada, como `documentation` ou `enhancement`.
3. Ligue a issue ao seu quadro e mova o cartão para a coluna de trabalho ativo.
4. No terminal, crie uma branch com o número da issue, como `docs/15-adiciona-participantes`.

**Tempo sugerido:** 20 min. Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"
    Crie a issue no site antes de abrir o terminal: é lá que você descobre o número dela.

??? tip "Pista 2: um conceito útil"
    Na lateral direita da issue, a engrenagem de **Projects** liga o cartão ao quadro sem sair da página.

??? tip "Pista 3: um ponto de atenção"
    Nome de branch não leva espaço nem `#`. Separe tipo, número e descrição curta com barra e hífens.

## 4. Pergunta de pesquisa

Como funcionam os **Issue Templates** do GitHub, e por que repositórios profissionais criam arquivos YAML ou Markdown em `.github/ISSUE_TEMPLATE/`? Um modelo evita que alguém esqueça informação vital, como o print do erro ou a versão do Python. Responda em 3 a 6 linhas na nota, com as fontes e, se puder, como testou na prática. Para buscar: *github issue templates*, *.github/ISSUE_TEMPLATE*, *padronizar issues github*.

## 5. Entrega

A entrega vai em `entregas/<seu-nome>/github/modulo-03/`, com a nota em `docs/nota-m03.md` e, em `entregaveis/`:

- `links.md`: link da issue e do quadro, ambos na sua conta.

Na nota, conte como estruturou a issue, como moveu o cartão e qual comando criou a branch. Branch, título do PR, modelo da nota e critérios estão em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Um exemplo do que contar na nota: "a aba **Issues** não aparecia no meu fork; ela vem desativada; liguei em *Settings*".

- [ ] A issue existe, com descrição estruturada, etiqueta e responsável.
- [ ] O cartão aparece no quadro, na coluna *In Progress* ou equivalente.
- [ ] O `git branch` mostra que estou na branch com o número da issue.
