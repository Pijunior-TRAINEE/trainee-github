---
titulo: "Módulo 6: Desafio Final - O Ciclo Colaborativo Completo no GitHub"
trilha: "github"
nivel: "avançado"
tempo_estimado: "45 minutos"
pre_requisitos: "Módulos 1 ao 5 (GitHub) e Trilha de Git"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "17/11/2026"
---

# Módulo 6: Desafio Final - O Ciclo Colaborativo Completo no GitHub

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Executar de ponta a ponta o fluxo colaborativo oficial de 6 passos da Pi Júnior sem consultar tutoriais passo a passo.
- Integrar gestão ágil (Issue e Kanban) com engenharia de software (Branch, Commits, Push, Pull Request e Code Review).
- Manter o ambiente local limpo e sincronizado após a conclusão de um ciclo de entrega na nuvem.

---

## 1. Mapa do conceito

### O que é

Este módulo é a simulação completa do fluxo de trabalho real de um consultor de projetos da Pi Júnior. Você vai percorrer os **seis pilares da colaboração**: (1) manter o repositório clonado e atualizado, (2) criar uma branch vinculada a uma tarefa planejada, (3) desenvolver com commits limpos e seguros, (4) publicar a branch na nuvem, (5) abrir um Pull Request rastreável e (6) passar por revisão, merge e sincronização final.

### Por que importa na Pi Júnior

Seja desenvolvendo um extrator de dados em **web scraping**, um painel em **dashboards** ou um fluxo de **agentes de IA**, este ciclo de 6 passos é o padrão operacional da empresa. Quem domina o *porquê* de cada etapa nunca trava quando um `push` é rejeitado ou quando um colega atualiza a `main` no meio do dia.

### Como se conecta com o resto

- **Vem antes:** Módulos 1 ao 5 da trilha de GitHub e toda a trilha de Git local.
- **Vem depois:** Nenhum.

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
| :--- | :--- |
| **Ciclo de 6 Passos** | Fluxo padrão: Clonar/Atualizar -> Branch -> Commits -> Push -> Pull Request -> Revisão e Merge. |
| **Rastreabilidade** | Capacidade de ligar uma linha de código a um commit, a um PR e à issue que originou a demanda. |
| **Sincronização Pós-Merge** | Ato de voltar à `main`, puxar a versão integrada (`git pull`) e apagar branches já utilizadas. |
| **Segurança de Repositório** | Garantia de que nenhuma chave de API, token ou dado sensível entrou no histórico remoto. |

---

## 2. Mínimo para começar

### O essencial

- **Passo 1 (Base):** `git switch main` + `git pull` (Nunca inicie uma tarefa a partir de uma base desatualizada).
- **Passo 2 (Isolamento):** `git switch -c feat/<numero-issue>-<descricao>` (Trabalhe isolado da `main`).
- **Passo 3 (Registro):** `git add` seletivo + `git commit` semântico (Nunca envie segredos ou arquivos temporários).
- **Passo 4 (Nuvem):** `git push -u origin <branch>` (Torne seu trabalho visível e seguro no GitHub).
- **Passo 5 e 6 (Revisão e Fechamento):** PR com `Closes #X` -> Code Review -> Merge -> Limpeza local e remota.

### Preparação do ambiente

Certifique-se de que está autenticado no GitHub, com o repositório de treino clonado na sua máquina e sem alterações não comitadas pendentes. Consulte o [guia de fluxo do GitHub (GitHub Flow)](https://docs.github.com/pt/get-started/using-github/github-flow).

Para conferir que o seu ambiente local está limpo e pronto para iniciar o desafio final, execute:

```bash
git switch main && git status

```

O resultado deve confirmar que você está na branch `main` e exibir *"nothing to commit, working tree clean"*.

### Material de apoio na Pi lib

!!! info "Leia antes de começar"
    [GitHub: Colaboração e Code Review](https://pijunior-ufmg.github.io/pi-lib/tools/github/): seção 5, guia prático "Do Clone ao Pull Request". O conteúdo de base fica na Pi lib; este módulo só traz o mínimo e o desafio.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
| --- | --- | --- | --- | --- |
| [Fluxo do GitHub (GitHub Flow) - GitHub Docs](https://docs.github.com/pt/get-started/using-github/github-flow) | documentação oficial | pt | 10 min | Revisar a visão geral do ciclo de vida de branches e Pull Requests. |

### Estou pronto para o desafio?

* [ ] Sei explicar de memória os 6 passos do fluxo colaborativo e por que cada um existe.
* [ ] Sei como resolver se o GitHub recusar meu `push` com a mensagem `fetch first`.
* [ ] Estou com o terminal aberto na pasta do repositório de treino e com a `main` limpa.

---

## 3. Desafio aberto
 
### Contexto
 
Você recebeu de um colega o `projeto-bagunca`, um programa em Python que lê as notas de uma turma, calcula a média de cada aluno e diz quem foi aprovado (média maior ou igual a 7). Ele funciona, mas está todo misturado na mesma pasta: código, teste, dados, rascunho, anotações pessoais e log. Sua missão é entregar esse projeto **organizado e funcionando**, passando por todo o ciclo colaborativo, da demanda no quadro da equipe até a integração na `main` do seu fork.
 
O ponto de partida está em `desafios/modulo-06/projeto-bagunca/`, na raiz do repositório.

### Enunciado
 
1. **Planejamento (no seu fork):** abra uma **Issue** detalhada propondo a organização do projeto e posicione o cartão no quadro Kanban (*Projects*).
2. **Base e branch:** atualize a `main` com o `upstream` e crie uma branch vinculada ao número da issue.
3. **Organização:** copie a pasta `desafios/modulo-06/projeto-bagunca` para `entregas/<seu-nome>/github/modulo-06/projeto-organizado/` e reorganize-a seguindo a estrutura abaixo. O projeto precisa continuar funcionando depois da reorganização.
4. **Segurança:** Rascunhos, anotações pessoais, logs e temporários não podem ser entregues no github.
5. **Entrega:** rode o verificador, envie a branch para o seu fork e abra um **Pull Request** vinculando o fechamento automático da issue (`Closes #...`), documentando como conferir o resultado e solicitando a revisão do seu parceiro.
6. **Revisão e fechamento:** ajuste o que o revisor pedir, revise o PR do seu parceiro e, após o merge, sincronize o ambiente local apagando a branch obsoleta.
### Estrutura de partida (o que você recebe)
 
```text
projeto-bagunca/
├── README.md
├── anotacoes_pessoais.txt
├── calcular_aprovacao.py
├── notas.csv
├── rascunho_calculo.py
├── saida.log
└── test_calculo.py
```
 
Antes de mexer em qualquer coisa, entre na pasta e rode `python calcular_aprovacao.py` e `python -m unittest discover` para ver o projeto funcionando.
 
### Estrutura esperada (o que você entrega)
 
```text
projeto-organizado/
├── src/
│   └── calcular_aprovacao.py
├── tests/
│   └── test_calculo.py
├── data/
│   └── notas.csv
├── .gitignore
└── README.md
```
 
Decida por conta própria o que é lixo e o que é projeto. Dica de critério: se o arquivo não ajuda quem vai trabalhar no projeto depois de você, ele não entra.
 
### Requisitos e restrições
 
- Todo o fluxo deve ser rastreável: Issue -> Branch com número da issue -> PR com `Closes #numero` -> Merge -> Issue fechada automaticamente. Issue, branch e PR vivem no seu fork.
- O projeto organizado deve **funcionar a partir da raiz da pasta**, com estes dois comandos:
  ```bash
  python src/calcular_aprovacao.py
  python -m unittest discover -s tests
  ```
 
  Mover arquivos quebra caminhos e imports. Encontrar e corrigir isso faz parte do desafio.
- O `README.md` deve ser atualizado com a nova estrutura e com os novos comandos.
- O `.gitignore` deve bloquear `.env`, `*.log` e `__pycache__/`.
- Faça **pelo menos 3 commits semânticos** em etapas lógicas (por exemplo: estrutura de pastas, correção de caminhos, limpeza e `.gitignore`). Um commit único com tudo não será aceito.
- Seu PR deve alterar **somente** arquivos dentro de `entregas/<seu-nome>/github/modulo-06/`.
- Arquivos sensíveis ou de teste local (como o `.env` falso) **não podem** aparecer nos arquivos alterados do Pull Request.
- Ao final, o comando `git branch` local deve listar apenas a `main`, e a pasta `projeto-organizado` deve estar presente nela após o `git pull`.
- Tempo sugerido para o desafio: 45 minutos.
### Pistas
 
Abra uma pista por vez, só quando estiver realmente travado.
 
??? tip "Pista 1: por onde começar"
 
    Comece pelo planejamento na nuvem (Issue e Kanban) antes de qualquer `git switch -c`. Depois de copiar o projeto, rode os dois comandos na cópia **antes de mexer em qualquer coisa**: assim você sabe o que funciona hoje e o que deve voltar a funcionar no fim.
 
??? tip "Pista 2: uma ferramenta ou conceito útil"
 
    Para o segredo, crie um `.env` com um valor falso na raiz do `projeto-organizado` e rode `git check-ignore -v .env`. Se nada for exibido, o arquivo **não** está ignorado. Para a organização, rode o verificador com frequência: ele diz exatamente o que falta.
 
    ```bash
    python desafios/modulo-06/verificar_entrega.py entregas/<seu-nome>/github/modulo-06/projeto-organizado
    ```
 
    Antes do `git push`, rode também `git status` e `git diff --staged` para auditar o que será enviado.
 
??? tip "Pista 3: um ponto de atenção"
 
    Depois de mover os arquivos, dois lugares param de funcionar: o caminho que `calcular_aprovacao.py` usa para ler o `notas.csv`, e o caminho que o teste usa para encontrar o código-fonte (procure o comentário `TODO(organizacao)` em `test_calculo.py`).
 
    Depois do merge na interface web, você ainda estará na branch antiga. Rode `git switch main`, `git pull origin main` e, por fim, `git branch -d <nome-da-branch>`.
 
### Critérios de pronto
 
O desafio está concluído quando:
 
- [ ] A Issue original, no seu fork, consta como **Closed** automaticamente após o merge do Pull Request.
- [ ] O verificador termina com `RESULTADO: projeto organizado corretamente.`
- [ ] A pasta `projeto-organizado` está integrada na `main` do seu fork, sem `.env`, rascunhos, anotações pessoais ou logs.
- [ ] O PR alterou apenas arquivos da sua pasta de entrega e o histórico mostra pelo menos 3 commits semânticos.
- [ ] Você revisou o PR de um parceiro (comentário ou aprovação registrados).
- [ ] Sua máquina local está limpa e atualizada, com apenas a `main` listada em `git branch`.
---

## 4. Pergunta de pesquisa

### A pergunta

Imagine que, mesmo com todo o cuidado, você comitou e deu `git push` de uma **chave de API secreta** para um repositório no GitHub, e percebeu isso logo após abrir o Pull Request. Por que simplesmente apagar a linha da chave em um novo commit **não resolve** o problema de segurança, e quais são as duas ações obrigatórias imediatas que você deve tomar?

### Por que essa pergunta

Vazamento de credenciais é o incidente mais grave em projetos de tecnologia. Saber como agir imediatamente diante de um vazamento protege tanto a Pi Júnior quanto os clientes que confiam seus sistemas à empresa.

### Por onde começar (opcional)

* Palavras-chave para buscar: *vazamento chave api github o que fazer, removing sensitive data from a repository github, revogar token vazado*.

### Como responder

Escreva de 3 a 6 linhas na sua nota (seção 5) contendo:

1. a resposta, com suas palavras;
2. as fontes consultadas (com link);
3. se possível, como você testou ou simulou a prevenção na prática.

---

## 5. Entregável documentado

### O que entregar

1. As **evidências** do desafio (veja abaixo).
2. Uma **nota em Markdown** com o modelo abaixo.

**Onde entregar:** no seu fork deste repositório, em `entregas/<seu-nome>/github/modulo-06/`, por meio de um **Pull Request** para a `main` do repositório oficial.

- **Branch:** `feat/github-m06-<seu-nome>`
- **Título do PR e dos commits:** `feat(github-m06): descrição curta`
- **Nome da nota:** `docs/nota-m06.md`

### Evidências e estrutura de arquivos

!!! info "Onde a prática acontece"
    Issues, quadro Kanban e Pull Requests de treino ficam **no seu fork** (em *Settings → Features*, habilite *Issues* e *Projects* no fork). O PR de **entrega** é o único que vai para o repositório oficial, e altera somente a sua pasta em `entregas/`. Guarde na pasta de entrega as evidências em texto:

    - `links.md`: links da Issue, do seu PR e da revisão do PR do parceiro (todos no fork)
    - `verificador.txt`: saída do verificador (`RESULTADO: projeto organizado corretamente.`)
    - `projeto-organizado/`: o projeto final, nesta pasta

```text
entregas/<seu-nome>/github/modulo-06/
├── docs/
│   └── nota-m06.md
├── entregaveis/
│   ├── (evidências listadas acima)
│   └── projeto-organizado/
└── README.md                  # Como reproduzir o exercício, passo a passo
```

Observações:

- O `README.md` deve explicar **como executar** o que foi feito, em passos que outra pessoa consiga repetir.
- Nunca crie uma pasta `.git` dentro da sua entrega, e não coloque segredos (chaves, tokens, `.env`) em nenhum arquivo.
- Nomes de arquivos e pastas em minúsculas, sem acentos e sem espaços (use hífen).

### Modelo da nota

````markdown
# Módulo 6 (GitHub - Desafio Final): nota de [Seu Nome]

## Contexto
O que eu precisava resolver, em 2 ou 3 frases.

## O que eu fiz
Links da Issue e do Pull Request, descrição do fluxo de 6 passos executado e os principais comandos utilizados.

## O que deu errado e como resolvi
Pelo menos um erro, dúvida ou beco sem saída que encontrei durante o ciclo colaborativo, e como saí dele.

## Resposta à pergunta de pesquisa
Minha resposta sobre por que apagar a chave num novo commit não basta e o que fazer imediatamente.

**Fontes:**
- [Título da fonte](link)

## Como reproduzir
Passo a passo resumido do ciclo colaborativo completo para que outro trainee consiga executar.

## Dúvidas que ficaram
O que ainda gostaria de aprofundar antes de iniciar os projetos reais nas trilhas técnicas.
````

### Como a nota é avaliada

Veja a rubrica (funciona, entendimento, pesquisa, documentação e autonomia) em "Como a nota é avaliada", no `README.md` do repositório.

---

Links verificados em: 17/11/2026
