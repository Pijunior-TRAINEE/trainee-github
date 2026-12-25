---
titulo: "Code review e README"
trilha: "github"
nivel: "intermediário"
tempo_estimado: "30 minutos"
pre_requisitos: "[Módulo 4](modulo-04-pull-requests.md)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "25/12/2026"
---

# Code review e README

Ao final, você revisa o código de um colega com respeito e atenção à segurança, usa os três tipos de revisão do GitHub e escreve um `README.md` que permite a qualquer pessoa rodar o projeto. Vem depois de [Pull Requests](modulo-04-pull-requests.md); o próximo é o [desafio final](modulo-06-exercicio-final.md).

**Tempo:** cerca de 1h05, sem contar a nota e a entrega: 10 nesta página, 25 nas leituras indicadas e 30 no desafio.

## 1. O mapa

**Code review** é a leitura das alterações por outra pessoa antes do merge. A regra de ouro: **revisa-se o código, nunca a pessoa**. O objetivo não é caçar erros, e sim espalhar conhecimento, não depender de uma pessoa só e barrar vazamentos.

```mermaid
flowchart TB
    A[Abrir o PR do colega] --> B[Ler Files changed]
    B --> C[Comentar nas linhas]
    C --> D{O que achei?}
    D -- só dúvidas --> E[Comment]
    D -- tudo certo --> F[Approve]
    D -- precisa mudar --> G[Request changes<br/>pede o ajuste antes do merge]
```

| O revisor confere | Pergunta |
|---|---|
| Objetivo | Atende à issue? |
| Leitura | Está legível? |
| Segurança | Há senhas ou chaves de API expostas? |
| Limpeza | Subiu o `.venv` ou algum arquivo de dados pesado? |

**Troque acusação por sugestão:**

| Evite | Prefira |
|---|---|
| "Isso está errado." | "Na linha 14, se a lista vier vazia, pode dar erro. Que tal tratarmos esse caso?" |
| "Que nome ruim." | "`x` guarda o preço, certo? `preco` deixaria a linha 8 mais fácil de ler." |
| "Ok." | "Gostei de separar a leitura do cálculo: ficou fácil de testar." |

O **`README.md`** é a porta de entrada do projeto: diz *o que ele faz* e *como rodar* em poucos minutos. O detalhe fica na pasta `docs/`. Um bom README tem título, descrição curta, como instalar, como usar, estrutura de pastas e responsáveis.

??? example "Veja um README curto e completo"
    ````markdown
    # Coleta de imóveis
    Lê anúncios de um site e salva título, preço e cidade em um CSV.

    ## Como instalar
    ```bash
    git clone git@github.com:exemplo/coleta-imoveis.git
    cd coleta-imoveis
    uv sync
    ```

    ## Como usar
    ```bash
    uv run coleta.py
    ```
    O resultado fica em `dados/imoveis.csv`.

    ## Estrutura de arquivos
    - `coleta.py`: lê as páginas e salva o CSV
    - `dados/`: resultados, fora do Git

    ## Responsáveis
    Ana Souza e Bruno Lima
    ````

!!! info "Na Pi Júnior"
    Os times mudam a cada semestre. Qualquer membro precisa conseguir clonar um projeto de meses atrás e rodá-lo sem ligar para o antigo autor. Sem README, a entrega para; sem revisão, chaves e dados pesados sobem para um repositório público.

## 2. Na prática

**Comente em uma linha.** Na aba **Files changed**, passe o mouse sobre o número da linha:

![Aba Files changed com o botão de mais ao lado da linha](../assets/github/gh-16-comentar-linha.png)

*Add single comment* publica na hora. *Start a review* junta vários comentários para enviar de uma vez.

**Envie a revisão** e escolha *Comment*, *Approve* ou *Request changes*:

![Página do PR com a aba Files changed e o botão Review changes](../assets/github/gh-17-enviar-revisao.png)

**Quem abriu o PR vê o pedido de ajuste assim:**

![Quadro de merge de um PR com o aviso Changes requested](../assets/github/gh-18-ajuste-pedido.png)

!!! danger "Achou uma chave de API na revisão?"
    Avise o autor e o líder do projeto na hora: quem abriu o PR já viu a chave. O que precisa ser feito em seguida é a pergunta de pesquisa do [módulo 6](modulo-06-exercicio-final.md).

**Confira se o projeto tem README,** na pasta principal:

```bash
ls -la README.md
```

**Leia:** as seções 4.3 (critérios e etiqueta) e 3.3 (estrutura do README) de [GitHub: Colaboração e Code Review, na Pi lib](https://pijunior-ufmg.github.io/pi-lib/tools/github/#43-criterios-e-etiqueta-de-code-review); [Sobre revisões de pull request](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews), para comentar em linhas (12 min); e [Sobre os READMEs](https://docs.github.com/pt/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) (10 min).

### Pronto para o desafio?

- [ ] Sei comentar em uma linha específica de um PR.
- [ ] Entendo a diferença entre o `README.md` e a pasta `docs/`.
- [ ] Sei o que fazer se encontrar uma chave exposta em uma revisão.

## 3. Desafio: revisar e documentar

Um repositório está sem instruções, e trainees novos perdem horas tentando rodá-lo. Além disso, um colega abriu um PR e precisa de revisão.

**Parte 1: revisão**

1. Abra o PR de um colega, no fork dele (ou um PR de exemplo indicado pelo líder), e leia a aba *Files changed*.
2. Deixe pelo menos um comentário em uma linha específica: respeitoso, e que proponha uma melhoria ou reconheça um acerto.
3. Finalize com o tipo adequado: *Comment*, *Approve* ou *Request changes*.

**Parte 2: documentação**

1. Em uma branch nova, crie ou reestruture o `README.md` do projeto com as seções *Descrição*, *Como instalar*, *Como usar*, *Estrutura de arquivos* e *Responsáveis*.
2. Qualquer pessoa deve conseguir clonar, instalar, rodar e entender as pastas sem ajuda.
3. Envie a melhoria por Pull Request.

**Tempo sugerido:** 30 min. Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"
    Na aba **Files changed**, passe o mouse sobre o número da linha e clique no `+` azul.

??? tip "Pista 2: um conceito útil"
    Para enviar vários comentários juntos, use *Start a review* e, no fim, o botão de concluir a revisão no topo direito.

??? tip "Pista 3: um ponto de atenção"
    No README, ponha os comandos em blocos de código (` ```bash `): o GitHub mostra o botão de copiar.

## 4. Pergunta de pesquisa

O que são os arquivos **`PULL_REQUEST_TEMPLATE.md`** e **`CODEOWNERS`**, na pasta `.github/`, e como eles automatizam a qualidade da revisão? Com vários projetos ao mesmo tempo, garantir que ninguém esqueça o checklist e que o líder certo seja avisado economiza horas. Responda em 3 a 6 linhas na nota, com as fontes e, se puder, como testou na prática. Para buscar: *github pull request template*, *github codeowners file*, *automatizar code review github*.

## 5. Entrega

A entrega vai em `entregas/<seu-nome>/github/modulo-05/`, com a nota em `docs/nota-m05.md` e, em `entregaveis/`:

- `links.md`: link da sua revisão no PR do colega e do PR do seu `README.md`.

Branch, título do PR, modelo da nota e critérios estão em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Um exemplo do que contar na nota: "comentei nas linhas, mas o colega não via nada; a revisão estava pendente; faltava enviá-la no fim".

- [ ] A minha revisão aparece na linha do tempo do PR de um colega.
- [ ] O `README.md` tem as cinco seções e os comandos em blocos copiáveis.
- [ ] O PR do `README.md` foi aberto para a `main` do meu fork.
