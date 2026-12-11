---
titulo: "Módulo 3: Gestão de Tarefas: Issues e Quadros Kanban (Projects)"
trilha: "github"
nivel: "iniciante"
tempo_estimado: "25 minutos"
pre_requisitos: "Módulo 2 (Sincronização)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "17/11/2026"
---

# Módulo 3: Gestão de Tarefas: Issues e Quadros Kanban (Projects)

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Redigir **Issues** claras, estruturadas e reproduzíveis para relatar bugs ou propor melhorias.
- Organizar e acompanhar o fluxo de trabalho da equipe utilizando o quadro Kanban do **GitHub Projects**.
- Vincular branches de código diretamente às tarefas planejadas através da numeração de issues.

---

## 1. Mapa do conceito

### O que é

Antes de abrir o editor de código, o time precisa combinar *o que* será feito e *quem* fará. No GitHub, cada unidade de trabalho é registrada como uma **Issue** — um cartão de tarefa que documenta um problema (bug), uma nova funcionalidade ou uma dúvida técnica, recebendo um número único (ex: `#12`). Para visualizar o andamento de todas as issues sem precisar perguntar a cada colega, utilizamos o **GitHub Projects**, um quadro visual em colunas (estilo Kanban: *A fazer*, *Em andamento*, *Em revisão*, *Concluído*).

### Por que importa na Pi Júnior

Nos projetos de **dashboards** e **web scraping** da Pi Júnior, os requisitos do cliente mudam e bugs aparecem em produção. Sem issues bem escritas, o código vira uma caixa-preta: ninguém sabe *por que* determinada linha foi alterada meses atrás. Além disso, o quadro Kanban permite que o gerente de projetos e a diretoria acompanhem gargalos em tempo real.

### Como se conecta com o resto

- **Vem antes:** Módulo 2 (Sincronização) e Trilha de Metodologia Ágil/Kanban.
- **Vem depois:** Módulo 4 (Pull Requests e Integração).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
| :--- | :--- |
| **Issue** | Cartão de registro de tarefa, bug ou melhoria dentro de um repositório, identificado por `#numero`. |
| **Assignee** | A pessoa da equipe responsável por executar e entregar aquela issue específica. |
| **Label (Rótulo)** | Etiqueta colorida que categoriza a natureza da tarefa (ex: `bug`, `enhancement`, `documentation`). |
| **GitHub Projects** | Quadro Kanban integrado ao GitHub onde as issues transitam entre colunas de status. |

---

## 2. Mínimo para começar

### O essencial

- **Anatomia de uma Boa Issue:** Título específico + Contexto/Problema + Comportamento Esperado + Passos para Reproduzir.
- **Rastreabilidade:** Incluir o número da issue no nome da branch (ex: `fix/12-erro-paginacao`).
- **Gestão Visual:** Mover o cartão no quadro *Projects* conforme o status real da tarefa muda.
- **Automações:** Palavras-chave como `Closes #12` na descrição de um Pull Request fecham a issue automaticamente após o merge.

### Preparação do ambiente

Acesse o **seu fork** pelo navegador e verifique se as abas **Issues** e **Projects** estão visíveis (em fork elas vêm desativadas: habilite em *Settings → General → Features*) no menu superior do repositório. Consulte o [guia oficial de Issues do GitHub](https://docs.github.com/pt/issues/tracking-your-work-with-issues/about-issues).

Para conferir que você tem permissão para criar tarefas, clique na aba **Issues** e verifique se o botão verde **New issue** está habilitado para o seu usuário.

### Material de apoio na Pi lib

!!! info "Leia antes de começar"
    [GitHub: Colaboração e Code Review](https://pijunior-ufmg.github.io/pi-lib/tools/github/): seção 1 ("Gestão de Tarefas e Revisão de Código") e Template 1 (descrição de Issue). O conteúdo de base fica na Pi lib; este módulo só traz o mínimo e o desafio.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
| :--- | :--- | :--- | :--- | :--- |
| [Sobre problemas (Issues) - GitHub Docs](https://docs.github.com/pt/issues/tracking-your-work-with-issues/about-issues) | documentação oficial | pt | 10 min | Compreender o ciclo de vida de uma issue, assignees e labels. |
| [Sobre o GitHub Projects - GitHub Docs](https://docs.github.com/pt/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) | tutorial | pt | 12 min | Ver como configurar colunas estilo Kanban e vincular issues ao quadro. |

### Estou pronto para o desafio?

- [ ] Consigo transformar uma reclamação vaga ("o site não funciona") em uma issue técnica detalhada.
- [ ] Sei como atribuir um responsável (`Assignee`) e uma etiqueta (`Label`) a uma tarefa.
- [ ] Entendo a relação entre o número `#` da issue e o nome da branch que vou criar no terminal.

---

## 3. Desafio aberto

### Contexto

Ao revisar a página inicial do seu fork do repositório deste módulo (`trainee-github`), a liderança técnica percebeu que o arquivo `README.md` ainda está com a descrição genérica do template e precisa de uma seção listando os membros da turma atual de trainees.

### Enunciado

Crie uma **Issue no seu fork** solicitando a adição da seção de participantes no `README.md` (incluindo o seu nome na proposta). A issue deve ser escrita em Markdown contendo seções claras para explicar o objetivo da tarefa, o resultado esperado e um passo a passo numerado de como verificar a alteração. Atribua a issue a si mesmo, aplique uma etiqueta adequada (como `documentation` ou `enhancement`), vincule-a ao quadro Kanban do projeto (movendo o cartão para a coluna de trabalho ativo) e crie localmente uma branch seguindo a convenção que referencia o número gerado para essa issue.

### Requisitos e restrições

- A issue deve usar formatação Markdown (`##` para subtítulos e listas numeradas).
- É obrigatório preencher os campos *Assignees* (você) e *Labels* (ex: `documentation`).
- A branch local criada deve conter o número exato da issue (ex: `docs/15-adiciona-participantes`).
- Tempo sugerido para o desafio: 20 minutos.

### Pistas

Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"

    Antes de abrir o terminal, crie a issue na interface web do GitHub para descobrir qual número único (`#X`) o sistema vai gerar para ela.

??? tip "Pista 2: uma ferramenta ou conceito útil"

    Na barra lateral direita da issue criada, procure pela engrenagem ou seção **Projects** para associar o cartão ao quadro Kanban do repositório sem sair da página.

??? tip "Pista 3: um ponto de atenção"

    Lembre-se de que o nome da branch não aceita espaços nem caracteres especiais como `#`. Use hífens para separar o tipo, o número e a descrição curta.

### Critérios de pronto

O desafio está concluído quando:

- [ ] A issue existe no repositório com descrição estruturada, label e assignee definidos.
- [ ] O cartão da issue aparece visível no quadro Kanban (*Projects*) na coluna *Em andamento* (ou equivalente).
- [ ] O comando `git branch` no seu terminal mostra que você está posicionado na branch vinculada ao número da issue.

---

## 4. Pergunta de pesquisa

### A pergunta

Como funcionam os **Issue Templates** (Modelos de Issue) no GitHub, e por que repositórios profissionais criam arquivos YAML ou Markdown dentro da pasta `.github/ISSUE_TEMPLATE/`?

### Por que essa pergunta

Na Pi Júnior, padronizar a abertura de chamados evita que membros esqueçam informações vitais (como prints de erro ou versão do Python) ao relatar um problema para a equipe técnica.

### Por onde começar (opcional)

- Palavras-chave para buscar: *github issue templates, .github/ISSUE_TEMPLATE, padronizar issues github*.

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

**Onde entregar:** no seu fork deste repositório, em `entregas/<seu-nome>/github/modulo-03/`, por meio de um **Pull Request** para a `main` do repositório oficial.

- **Branch:** `feat/github-m03-<seu-nome>`
- **Título do PR e dos commits:** `feat(github-m03): descrição curta`
- **Nome da nota:** `docs/nota-m03.md`

### Evidências e estrutura de arquivos

!!! info "Onde a prática acontece"
    Issues, quadro Kanban e Pull Requests de treino ficam **no seu fork** (em *Settings → Features*, habilite *Issues* e *Projects* no fork). O PR de **entrega** é o único que vai para o repositório oficial, e altera somente a sua pasta em `entregas/`. Guarde na pasta de entrega as evidências em texto:

    - `links.md`: link da Issue e do quadro Kanban, ambos no seu fork

```text
entregas/<seu-nome>/github/modulo-03/
├── docs/
│   └── nota-m03.md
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
# Módulo 3 (GitHub): nota de [Seu Nome]

## Contexto
O que eu precisava resolver, em 2 ou 3 frases.

## O que eu fiz
Como estruturei a issue, o link direto para ela, como movimentei o Kanban e o comando de criação da branch.

## O que deu errado e como resolvi
Pelo menos um erro, dúvida ou beco sem saída que encontrei, e como saí dele.

## Resposta à pergunta de pesquisa
Minha resposta sobre a utilidade dos Issue Templates na pasta `.github`.

**Fontes:**
- [Título da fonte](link)

## Como reproduzir
Passos para criar uma issue padronizada e vinculá-la ao fluxo de trabalho.

## Dúvidas que ficaram
O que ainda não está claro para mim sobre gestão de tarefas no GitHub.
````

### Como a nota é avaliada

Veja a rubrica (funciona, entendimento, pesquisa, documentação e autonomia) em "Como a nota é avaliada", no `README.md` do repositório.

---

Links verificados em: 17/11/2026
