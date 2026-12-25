---
titulo: "Pull Requests: pedir revisão e juntar"
trilha: "github"
nivel: "intermediário"
tempo_estimado: "30 minutos"
pre_requisitos: "[Módulo 3](modulo-03-gestao-de-tarefas.md)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "25/12/2026"
---

# Pull Requests: pedir revisão e juntar

Ao final, você abre um Pull Request que explica o que mudou, por que e como testar, liga o PR à issue e conhece as três formas de juntar o código. Vem depois de [Issues e quadro](modulo-03-gestao-de-tarefas.md); o próximo é [Code review e README](modulo-05-code-review-documentacao.md).

**Tempo:** cerca de 55 min, sem contar a nota e a entrega: 10 nesta página, 20 nas leituras indicadas e 25 no desafio.

## 1. O mapa

Um **Pull Request (PR)** não é só um botão para juntar código. É um **pedido de revisão**: "terminei esta branch; leiam as diferenças e, se estiver tudo certo, juntem à `main`". Você já abriu o seu primeiro no pi-treino; aqui você aprende a fazer um bom.

```mermaid
flowchart TB
    A[git push da branch] --> B[Abrir o PR]
    B --> C[Pedir revisão]
    C --> D{Aprovado?}
    D -- pediram ajuste --> E[Novo commit e git push<br/>na mesma branch]
    E --> C
    D -- sim --> F[Merge]
    F --> G[Apagar a branch e<br/>atualizar a main]
```

| Termo | O que é |
|---|---|
| Pull Request (PR) | O pedido para revisar uma branch e juntá-la a outra, em geral a `main`. |
| *Diff* | A comparação linha a linha: verde entrou, vermelho saiu. |
| `Closes #12` | Escrito na descrição, fecha a issue 12 sozinho quando o merge acontece. |
| *Squash and merge* | Junta todos os commits do PR em um só antes de levar para a `main`. |

**Um bom PR tem:** título claro, resumo do que foi feito, vínculo com a issue, passo a passo de como testar e um checklist. E é **pequeno**: PRs com milhares de linhas demoram a ser revisados e escondem bugs.

!!! info "Na Pi Júnior"
    Um erro enviado direto para a `main` pode derrubar o atendimento de um cliente real. O PR faz toda alteração passar por revisão, documenta as decisões e atualiza o quadro ao fechar a issue.

## 2. Na prática

**1. Confira o que vai no PR,** com a branch já enviada (`git push -u origin <branch>`):

```bash
git log main..HEAD --oneline
```

A lista mostra os commits da sua branch que ainda não estão na `main`:

![Terminal: git log main..HEAD lista os dois commits da branch](../assets/github/gh-20-commits-do-pr.png)

**2. Abra o PR.** Depois do `git push`, a página do repositório mostra este aviso:

![Aviso amarelo do GitHub com o botão Compare and pull request marcado](../assets/github/gh-12-compare-pull-request.png)

**3. Confira para onde ele vai.** Em um fork, o GitHub sugere o repositório **oficial** como destino. No desafio deste módulo, troque para o **seu fork**; nas entregas, deixe o oficial.

![Tela de abertura do PR: base, para onde vai, e head, de onde vem](../assets/github/gh-13-base-e-origem.png)

**4. Escreva a descrição e peça revisão:**

![Página de um PR: descrição, revisor na lateral e a aba Files changed](../assets/github/gh-14-pr-por-dentro.png)

??? example "Veja uma descrição preenchida"
    Para a issue 12, a da coleta que parava na página 2:

    ```markdown
    ## O que foi feito
    A coleta agora segue o botão "próxima" até a última página.

    ## Por que
    Só os 20 primeiros anúncios eram salvos. Closes #12

    ## Como testar
    1. Rode `uv run coleta.py`.
    2. Confira se o CSV tem mais de 20 linhas.

    ## Checklist
    - [x] Rodei a coleta completa
    - [x] Não há senhas nem dados pesados no PR
    ```

**5. Junte,** depois da aprovação. O GitHub oferece três formas:

![Menu do botão de merge com Create a merge commit, Squash and merge e Rebase and merge](../assets/github/gh-15-formas-de-merge.png)

**6. Limpe.** Apague a branch no GitHub e, no terminal:

```bash
git switch main
git pull
git branch -d <branch>
```

**Leia:** a seção 4.2 e o Template 2 (descrição de PR) de [GitHub: Colaboração e Code Review, na Pi lib](https://pijunior-ufmg.github.io/pi-lib/tools/github/#42-o-fluxo-colaborativo-em-seis-passos); [Sobre pull requests](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests), para entender *base* e *compare* (12 min); e [Vincular um pull request a uma issue](https://docs.github.com/pt/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue), com as palavras `Closes`, `Fixes` e `Resolves` (8 min).

### Pronto para o desafio?

- [ ] Sei conferir se o PR vai da minha branch para a `main` certa.
- [ ] Entendo por que escrever "como testar" economiza o tempo do revisor.
- [ ] Sei corrigir algo depois de o PR já estar aberto.

## 3. Desafio: um PR completo

Na branch que você criou no [módulo 3](modulo-03-gestao-de-tarefas.md), resolva a issue e submeta o trabalho.

1. Faça a alteração, o commit e o `git push`.
2. Abra um PR para a `main` **do seu fork**. Confira o *base repository*.
3. Escreva a descrição em Markdown com as seções *O que foi feito*, *Por que* (com `Closes #<numero-da-issue>`), *Como testar* e *Checklist*, com caixas marcadas (`- [x]`).
4. Peça a revisão de um colega ou líder em *Reviewers*.
5. Abra a aba **Files changed** e revise as suas próprias linhas.

**Tempo sugerido:** 25 min. Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"
    Depois do `git push` de uma branch nova, o próprio terminal mostra um link para abrir o PR, e a página do repositório mostra o botão **Compare & pull request**.

??? tip "Pista 2: um conceito útil"
    Antes de clicar em *Create pull request*, role a página até o *diff* e veja se nenhum arquivo indevido ou senha foi junto.

??? tip "Pista 3: um ponto de atenção"
    Achou um erro com o PR já aberto? **Não feche o PR.** Corrija, faça um novo commit e rode `git push` na mesma branch: ele se atualiza sozinho.

??? tip "O colega não aparece em Reviewers?"
    No seu fork, só aparecem pessoas com acesso a ele. Adicione o colega em **Settings → Collaborators** e espere que aceite o convite.

## 4. Pergunta de pesquisa

Quais são as diferenças práticas entre **Create a merge commit**, **Squash and merge** e **Rebase and merge**, e quando cada uma é mais indicada? Ao liderar projetos, você vai decidir se o histórico guarda cada pequeno commit ou uma entrega única por funcionalidade. Responda em 3 a 6 linhas na nota, com as fontes e, se puder, como testou na prática. Para buscar: *merge commit vs squash vs rebase github*, *estratégias de merge pull request*.

## 5. Entrega

A entrega vai em `entregas/<seu-nome>/github/modulo-04/`, com a nota em `docs/nota-m04.md` e, em `entregaveis/`:

- `links.md`: link do PR aberto no seu fork, com `Closes #...`.

Branch, título do PR, modelo da nota e critérios estão em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Um exemplo do que contar na nota: "abri o PR de treino no repositório oficial; li o *base repository* e troquei para o meu fork".

- [ ] O PR está aberto, da minha branch para a `main` do meu fork.
- [ ] A lateral mostra a issue em *Development* e pelo menos um *Reviewer*.
- [ ] A descrição tem as seções pedidas e o checklist preenchido.
