---
titulo: "Módulo 5: Code Review e Documentação (README.md)"
trilha: "github"
nivel: "intermediário"
tempo_estimado: "30 minutos"
pre_requisitos: "Módulo 4 (Pull Requests)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "17/11/2026"
---

# Módulo 5: Code Review e Documentação (README.md)

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Conduzir uma revisão de código (**Code Review**) construtiva, focada na qualidade do software e na segurança.
- Aplicar os três estados de revisão no GitHub (*Comment*, *Approve* e *Request changes*).
- Redigir um arquivo **`README.md`** completo e funcional que permita a qualquer membro instalar e rodar o projeto do zero.

---

## 1. Mapa do conceito

### O que é

**Code Review** (revisão de código) é a leitura atenta das alterações propostas em um Pull Request por outra pessoa da equipe antes da integração final. A regra de ouro é: **revisa-se o código, nunca a pessoa**. O objetivo não é "caçar erros de colegas", mas espalhar conhecimento pelo time, evitar pontos únicos de falha e barrar vazamentos de segurança. Já o **`README.md`** é a vitrine e o manual de instruções rápido do repositório: responde *o que o projeto faz* e *como executá-lo* em poucos minutos.

### Por que importa na Pi Júnior

Na Pi Júnior, a rotatividade semestral de projetos exige que qualquer membro consiga clonar um repositório de **web scraping** ou **dashboards** criado meses antes e colocá-lo para rodar sem precisar ligar para o antigo autor. Um `README.md` negligenciado paralisa entregas, e a falta de Code Review permite que chaves de API ou arquivos pesados de dados subam para o repositório público.

### Como se conecta com o resto

- **Vem antes:** Módulo 4 (Pull Requests e Integração de Código).
- **Vem depois:** Módulo 6 (Desafio Final: O Ciclo Colaborativo Completo).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
| :--- | :--- |
| **Code Review** | Processo colaborativo de inspeção de um Pull Request para validar lógica, legibilidade e segurança. |
| **Request Changes** | Status de revisão que bloqueia o merge até que o autor corrija problemas apontados no código. |
| **Approve** | Status de revisão que confirma que o código atende aos critérios e está pronto para entrar na `main`. |
| **README.md** | Arquivo Markdown na raiz do projeto que serve como porta de entrada e guia de instalação/uso. |

---

## 2. Mínimo para começar

### O essencial

- **Checklist do Revisor:** Atende à issue? Está legível? Há senhas/chaves de API expostas? Há arquivos de ambiente virtual (`.venv`) ou dados pesados commitados?
- **Comunicação Empática:** Troque acusações (*"Isso está errado"*) por perguntas e sugestões construtivas (*"Na linha 14, se a lista vier vazia, pode dar erro. Que tal tratarmos esse caso?"*).
- **Ações de Revisão:** *Comment* (apenas dúvidas/observações), *Approve* (tudo certo) e *Request changes* (ajuste obrigatório).
- **Anatomia de um Bom README:** Título + Descrição curta + Como instalar + Como usar + Estrutura de pastas + Responsáveis.

### Preparação do ambiente

Acesse a aba **Pull Requests** do fork de um colega (ou o seu, em dupla) e localize o PR de um colega (ou um PR de exemplo indicado pelo líder). Consulte o [guia oficial sobre revisão de alterações em Pull Requests](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews).

Para conferir se o projeto possui um `README.md` na raiz do seu repositório local, execute:

```bash
ls -la README.md

```

O terminal deve confirmar a existência do arquivo na pasta principal do projeto.

### Material de apoio na Pi lib

!!! info "Leia antes de começar"
    [GitHub: Colaboração e Code Review](https://pijunior-ufmg.github.io/pi-lib/tools/github/): seção 4.3 (critérios e etiqueta de code review) e seção 3.3 (estrutura de `README.md`). O conteúdo de base fica na Pi lib; este módulo só traz o mínimo e o desafio.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
| --- | --- | --- | --- | --- |
| [Sobre revisões de pull request - GitHub Docs](https://docs.github.com/pt/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews) | documentação oficial | pt | 12 min | Aprender a comentar em linhas específicas na aba *Files changed*. |
| [Sobre os READMEs - GitHub Docs](https://docs.github.com/pt/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | tutorial | pt | 10 min | Boas práticas de estruturação visual e clareza para a página inicial do repositório. |

### Estou pronto para o desafio?

* [ ] Sei como adicionar um comentário em uma linha específica do código dentro da aba *Files changed* de um PR.
* [ ] Entendo a diferença entre `README.md` (guia rápido de execução) e a pasta `docs/` (documentação detalhada).
* [ ] Sei o que fazer imediatamente caso encontre uma chave de API exposta durante uma revisão.

---

## 3. Desafio aberto

### Contexto

Um repositório da Pi Júnior está sem instruções claras de como rodar o projeto, o que está fazendo novos trainees perderem horas configurando o ambiente. Além disso, um colega acabou de abrir um Pull Request e precisa de uma revisão técnica antes de integrar o código.

### Enunciado

Este desafio possui duas frentes práticas:

1. **Revisão:** Acesse o Pull Request de um colega (aberto no fork dele), analise a aba *Files changed*, deixe pelo menos um comentário construtivo em uma linha específica utilizando a ferramenta de revisão do GitHub e finalize sua revisão escolhendo o status adequado (*Comment*, *Approve* ou *Request changes*).
2. **Documentação:** Em uma nova branch, elabore ou reestruture o arquivo `README.md` do projeto de modo que qualquer pessoa consiga clonar, instalar dependências, executar o código e entender a organização de pastas sem ajuda externa, submetendo essa melhoria via Pull Request.

### Requisitos e restrições

* O comentário no Code Review deve ser respeitoso, específico e propor uma melhoria ou validar um ponto positivo.
* O `README.md` deve conter obrigatoriamente as seções: *Descrição*, *Como instalar*, *Como usar*, *Estrutura de arquivos* e *Responsáveis*.
* Tempo sugerido para o desafio: 30 minutos.

### Pistas

Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"

```
Para comentar em uma linha específica de um PR, vá na aba **Files changed**, passe o mouse sobre o número da linha desejada e clique no ícone azul com o sinal de `+` que aparecerá.

```

??? tip "Pista 2: uma ferramenta ou conceito útil"

```
Ao clicar em *Add a single comment*, o comentário vai direto; ao clicar em *Start a review*, você agrupa vários comentários e os envia todos juntos ao clicar em **Finish your review** no topo direito.

```

??? tip "Pista 3: um ponto de atenção"

```
No `README.md`, coloque todos os comandos de terminal dentro de blocos de código (` ```bash `) para que o GitHub habilite automaticamente o botão de "copiar" para quem estiver lendo.

```

### Critérios de pronto

O desafio está concluído quando:

* [ ] Sua revisão está registrada publicamente na linha do tempo do Pull Request de um colega.
* [ ] O seu `README.md` está formatado com blocos de código copiáveis e contém todas as seções obrigatórias.
* [ ] O PR com o novo `README.md` foi aberto apontando para a `main`.

---

## 4. Pergunta de pesquisa

### A pergunta

O que é um arquivo **`PULL_REQUEST_TEMPLATE.md`** e o arquivo **`CODEOWNERS`** dentro da pasta `.github/`, e como eles automatizam a qualidade do Code Review em equipes de desenvolvimento?

### Por que essa pergunta

À medida que a Pi Júnior cresce e gerencia múltiplos projetos simultâneos, garantir que ninguém esqueça o checklist de revisão e que o líder técnico certo seja notificado automaticamente economiza horas de gestão.

### Por onde começar (opcional)

* Palavras-chave para buscar: *github pull request template, github codeowners file, automatizar code review github*.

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

**Onde entregar:** no seu fork deste repositório, em `entregas/<seu-nome>/github/modulo-05/`, por meio de um **Pull Request** para a `main` do repositório oficial.

- **Branch:** `feat/github-m05-<seu-nome>`
- **Título do PR e dos commits:** `feat(github-m05): descrição curta`
- **Nome da nota:** `docs/nota-m05.md`

### Evidências e estrutura de arquivos

!!! info "Onde a prática acontece"
    Issues, quadro Kanban e Pull Requests de treino ficam **no seu fork** (em *Settings → Features*, habilite *Issues* e *Projects* no fork). O PR de **entrega** é o único que vai para o repositório oficial, e altera somente a sua pasta em `entregas/`. Guarde na pasta de entrega as evidências em texto:

    - `links.md`: link da sua revisão no PR do colega e do PR do seu `README.md`

```text
entregas/<seu-nome>/github/modulo-05/
├── docs/
│   └── nota-m05.md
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
# Módulo 5 (GitHub): nota de [Seu Nome]

## Contexto
O que eu precisava resolver, em 2 ou 3 frases.

## O que eu fiz
O link do PR que revisei, o feedback que deixei e como estruturei o novo `README.md`.

## O que deu errado e como resolvi
Pelo menos um erro, dúvida ou beco sem saída que encontrei, e como saí dele.

## Resposta à pergunta de pesquisa
Minha resposta explicando o funcionamento de `PULL_REQUEST_TEMPLATE.md` e `CODEOWNERS`.

**Fontes:**
- [Título da fonte](link)

## Como reproduzir
Passos para realizar um Code Review completo no GitHub e estruturar um README profissional.

## Dúvidas que ficaram
O que ainda não está claro para mim sobre revisão de código e documentação.
````

### Como a nota é avaliada

Veja a rubrica (funciona, entendimento, pesquisa, documentação e autonomia) em "Como a nota é avaliada", no `README.md` do repositório.

---

Links verificados em: 17/11/2026
