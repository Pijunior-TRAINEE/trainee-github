---
titulo: "Módulo 4: Pull Requests e Integração de Código"
trilha: "github"
nivel: "intermediário"
tempo_estimado: "30 minutos"
pre_requisitos: "Módulo 3 (Issues e Kanban)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "17/11/2026"
---

# Módulo 4: Pull Requests e Integração de Código

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Abrir um **Pull Request (PR)** bem estruturado, explicando *o que* mudou, *por que* mudou e *como testar*.
- Utilizar palavras-chave de fechamento automático (`Closes #numero`) para conectar código à gestão de tarefas.
- Compreender as três estratégias de integração no GitHub (*Merge commit*, *Squash* e *Rebase*) e limpar branches obsoletas após a aprovação.

---

## 1. Mapa do conceito

### O que é

Um **Pull Request (PR)** não é apenas um botão para juntar código; é um **pedido formal de revisão** e um espaço de diálogo. Ao abrir um PR, você está dizendo ao time: *"Terminei o trabalho nesta branch; por favor, analisem as diferenças linha a linha (diff) e, se estiver tudo certo, integrem à branch oficial (`main`)"*. É a barreira de proteção que impede que código quebrado ou sem revisão chegue ao cliente.

### Por que importa na Pi Júnior

Em um projeto de **agentes de IA** ou **chatbots** em produção, um erro simples enviado direto para a `main` pode derrubar o atendimento de um cliente real. O Pull Request garante que toda alteração passe por validação, gera histórico documentado das decisões técnicas e automatiza a atualização do quadro Kanban ao fechar issues vinculadas.

### Como se conecta com o resto

- **Vem antes:** Módulo 3 (Issues e Kanban).
- **Vem depois:** Módulo 5 (Code Review e Documentação com README).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
| :--- | :--- |
| **Pull Request (PR)** | Solicitação formal no GitHub para revisar e integrar alterações de uma branch para outra (geralmente `main`). |
| **Diff (Diferença)** | Visualização linha a linha do que foi adicionado (verde) ou removido (vermelho) em relação à branch base. |
| **Closes #X** | Palavra-chave na descrição do PR que fecha automaticamente a issue `#X` quando o merge é concluído. |
| **Squash and Merge** | Estratégia que condensa todos os commits de um PR em um único commit limpo antes de integrar à `main`. |

---

## 2. Mínimo para começar

### O essencial

- **Fluxo:** Push da branch -> Abrir PR no GitHub -> Indicar Revisores -> Aguardar Aprovação -> Merge -> Apagar branch.
- **Anatomia de um Bom PR:** Título claro + Resumo do que foi feito + Vínculo com Issue (`Closes #...`) + Passo a passo de como testar + Checklist.
- **Tamanho Ideal:** Prefira PRs pequenos e focados; PRs gigantes com milhares de linhas demoram para serem revisados e escondem bugs.
- **Limpeza Pós-Merge:** Após integrar na nuvem, apague a branch remota e rode `git switch main`, `git pull` e `git branch -d <branch>` localmente.

### Preparação do ambiente

Certifique-se de ter uma branch com pelo menos um commit enviado (`git push -u origin <branch>`) no repositório de treino. Consulte a [documentação oficial sobre Pull Requests no GitHub](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests).

Para conferir quais commits da sua branch ainda não estão na `main` antes de abrir o PR, execute:

```bash
git log main..HEAD --oneline

```

O terminal mostrará exatamente a lista de commits que farão parte do seu Pull Request.

### Material de apoio na Pi lib

!!! info "Leia antes de começar"
    [GitHub: Colaboração e Code Review](https://pijunior-ufmg.github.io/pi-lib/tools/github/): seção 4.2 (fluxo colaborativo em seis passos) e Template 2 (descrição de PR). O conteúdo de base fica na Pi lib; este módulo só traz o mínimo e o desafio.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
| --- | --- | --- | --- | --- |
| [Sobre pull requests - GitHub Docs](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) | documentação oficial | pt | 12 min | Entender a seleção de branch base (`main`) vs branch de comparação (`compare`). |
| [Vincular um pull request a um problema - GitHub Docs](https://docs.github.com/pt/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue) | tutorial | pt | 8 min | Conferir a lista oficial de palavras-chave (`Closes`, `Fixes`, `Resolves`). |

### Estou pronto para o desafio?

* [ ] Sei conferir se a seta de comparação do PR está apontando da minha branch para a `main`.
* [ ] Entendo por que escrever "Como testar" na descrição do PR economiza tempo do revisor.
* [ ] Sei como atualizar o PR caso precise fazer um ajuste depois de já tê-lo aberto.

---

## 3. Desafio aberto

### Contexto

Você desenvolveu a correção para a issue criada no módulo anterior na sua branch isolada. Agora precisa submeter esse código para avaliação da diretoria técnica da Pi Júnior através de um Pull Request completo e rastreável.

### Enunciado

Realize uma alteração funcional ou documental na sua branch vinculada à issue do Módulo 3, faça o commit e envie-a para o GitHub. Em seguida, abra um **Pull Request** direcionado para a branch `main` **do seu fork** (confira o *base repository* na tela de criação, pois por padrão o GitHub sugere o repositório oficial). A descrição do PR deve ser estruturada em Markdown contendo as seções: *O que foi feito*, *Por que* (utilizando a sintaxe de fechamento automático da sua issue), *Como testar* e um *Checklist* de verificação. Por fim, atribua um colega ou líder como revisor (*Reviewer*) e inspecione a aba *Files changed* para validar seu próprio diff.

### Requisitos e restrições

* A branch base do PR deve ser a `main` **do seu fork**.
* A descrição deve conter a palavra-chave `Closes #<numero-da-issue>` conectada à issue criada anteriormente.
* O checklist deve usar caixas de seleção Markdown (`- [x]`).
* Tempo sugerido para o desafio: 25 minutos.

### Pistas

Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"

```
Assim que você dá `git push` em uma branch nova, o próprio terminal exibe um link direto para abrir o PR, e a página inicial do repositório no GitHub mostra um banner amarelo com o botão **Compare & pull request**.

```

??? tip "Pista 2: uma ferramenta ou conceito útil"

```
Antes de clicar em *Create pull request*, role a página para baixo até o final para visualizar o **diff** (linhas verdes e vermelhas) e ter certeza de que nenhum arquivo lixo ou senha foi junto por engano.

```

??? tip "Pista 3: um ponto de atenção"

```
Se você perceber um erro de digitação depois de já ter aberto o PR, **não feche o PR**. Basta corrigir no seu computador, fazer um novo `git commit` e rodar `git push` na mesma branch que o PR será atualizado automaticamente.

```

### Critérios de pronto

O desafio está concluído quando:

* [ ] O Pull Request está aberto no repositório apontando da sua branch para a `main`.
* [ ] A barra lateral direita do PR mostra a issue vinculada na seção *Development* e pelo menos um *Reviewer* selecionado.
* [ ] A descrição está formatada com seções claras e checklist preenchido.

---

## 4. Pergunta de pesquisa

### A pergunta

Quais são as diferenças práticas entre as três opções de integração de um Pull Request no GitHub (**Create a merge commit**, **Squash and merge** e **Rebase and merge**), e em qual cenário cada uma delas é mais indicada?

### Por que essa pergunta

Ao liderar projetos na Pi Júnior, você precisará decidir como o histórico da branch oficial deve ser mantido: se preservando cada pequeno commit de progresso ou condensando tudo em entregas únicas por funcionalidade.

### Por onde começar (opcional)

* Palavras-chave para buscar: *merge commit vs squash vs rebase github, estrategias de merge pull request*.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou a resposta na prática.

---

## 5. Entregável documentado

### O que entregar

1. As **evidências** do desafio (veja abaixo).
2. Uma **nota em Markdown** com o modelo abaixo.

**Onde entregar:** no seu fork deste repositório, em `entregas/<seu-nome>/github/modulo-04/`, por meio de um **Pull Request** para a `main` do repositório oficial.

- **Branch:** `feat/github-m04-<seu-nome>`
- **Título do PR e dos commits:** `feat(github-m04): descrição curta`
- **Nome da nota:** `docs/nota-m04.md`

### Evidências e estrutura de arquivos

!!! info "Onde a prática acontece"
    Issues, quadro Kanban e Pull Requests de treino ficam **no seu fork** (em *Settings → Features*, habilite *Issues* e *Projects* no fork). O PR de **entrega** é o único que vai para o repositório oficial, e altera somente a sua pasta em `entregas/`. Guarde na pasta de entrega as evidências em texto:

    - `links.md`: link do Pull Request aberto no seu fork (com `Closes #...`)

```text
entregas/<seu-nome>/github/modulo-04/
├── docs/
│   └── nota-m04.md
├── entregaveis/
│   └── (evidências listadas acima)
└── README.md                  # Como reproduzir o exercício, passo a passo
```

Observações:

- O `README.md` deve explicar **como executar** o que foi feito, em passos que outra pessoa consiga repetir.
- Nunca crie uma pasta `.git` dentro da sua entrega, e não coloque segredos (chaves, tokens, `.env`) em nenhum arquivo.
- Nomes de arquivos e pastas em minúsculas, sem acentos e sem espaços (use hífen).

### Modelo da nota

````markdown
# Módulo 4 (GitHub): nota de [Seu Nome]

## Contexto
O que eu precisava resolver, em 2 ou 3 frases.

## O que eu fiz
Os comandos utilizados para publicar a branch, o link do Pull Request aberto e a estrutura da descrição utilizada.

## O que deu errado e como resolvi
Pelo menos um erro, dúvida ou beco sem saída que encontrei, e como saí dele.

## Resposta à pergunta de pesquisa
Minha resposta comparando Merge Commit, Squash e Rebase.

**Fontes:**
- [Título da fonte](link)

## Como reproduzir
Passos para abrir um Pull Request padronizado e vinculá-lo a uma issue.

## Dúvidas que ficaram
O que ainda não está claro para mim sobre Pull Requests.
````

### Como a nota é avaliada

Veja a rubrica (funciona, entendimento, pesquisa, documentação e autonomia) em "Como a nota é avaliada", no `README.md` do repositório.

---

Links verificados em: 17/11/2026
