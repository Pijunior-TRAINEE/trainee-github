---
titulo: "Módulo 2: Sincronização: Push, Fetch e Pull"
trilha: "github"
nivel: "iniciante"
tempo_estimado: "30 minutos"
pre_requisitos: "Módulo 1 (Repositórios Remotos)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "17/11/2026"
---

# Módulo 2: Sincronização: Push, Fetch e Pull

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Enviar alterações locais para o repositório remoto de forma segura utilizando `git push`.
- Diferenciar o comportamento de inspeção (`git fetch`) do comportamento de atualização direta (`git pull`).
- Diagnosticar e resolver o erro comum de rejeição de envio (`fetch first`).

---

## 1. Mapa do conceito

### O que é

Clonar um repositório acontece apenas uma vez; no dia a dia, você mantém o seu computador sincronizado com a nuvem através de três movimentos: **empurrar** (`push`), **espiar** (`fetch`) e **puxar** (`pull`). O Git guarda na sua máquina uma "lembrança" de como estava o servidor na última conversa (chamada de `origin/main`). O `fetch` apenas atualiza essa lembrança para você ver o que mudou sem mexer nos seus arquivos. Já o `pull` traz as novidades e as funde imediatamente ao seu código atual.

### Por que importa na Pi Júnior

Em equipes de **chatbots** ou **agentes de IA**, vários desenvolvedores enviam melhorias ao longo do dia. Se você começar a programar sem puxar as atualizações recentes da equipe, ou tentar enviar seu código por cima do trabalho de um colega, o GitHub bloqueará seu envio para proteger o histórico. Dominar esse ciclo evita perda de código e conflitos desnecessários.

### Como se conecta com o resto

- **Vem antes:** Módulo 1 (Repositórios Remotos, Origin e Clonagem).
- **Vem depois:** Módulo 3 (Gestão de Tarefas com Issues e Kanban).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
| :--- | :--- |
| **git push** | Envia os seus commits locais para ficarem disponíveis no repositório remoto (`origin`). |
| **git fetch** | Baixa informações sobre novos commits do GitHub para a memória local sem alterar seus arquivos. |
| **git pull** | Executa um `fetch` seguido imediatamente de um `merge`, atualizando seus arquivos locais. |
| **origin/main** | Ponteiro local que guarda a posição da branch `main` remota na última vez em que houve conexão. |
| **fetch first** | Mensagem de erro do GitHub recusando um `push` porque existem commits novos na nuvem que você ainda não baixou. |

---

## 2. Mínimo para começar

### O essencial

- **Primeiro Envio de Branch:** `git push -u origin <branch>` (Cria o vínculo de rastreamento entre sua branch local e a remota).
- **Envios Seguintes:** `git push` (Envia novos commits após o vínculo já estar criado).
- **Espiar Novidades:** `git fetch` (Atualiza `origin/main` com segurança antes de decidir integrar).
- **Atualizar Ambiente:** `git pull` (Traz e mescla as mudanças da nuvem para a sua pasta de trabalho).

### Preparação do ambiente

Abra o terminal dentro do repositório clonado no Módulo 1 (`trainee-github`). Certifique-se de que não possui alterações pendentes sem commit antes de testar comandos de sincronização. Consulte a [documentação oficial sobre sincronização no GitHub](https://docs.github.com/pt/get-started/using-git/getting-changes-from-a-remote-repository).

Para conferir o estado atual das suas branches locais e remotas, execute:

```bash
git branch -a

```

O resultado listará as suas branches locais (em branco/verde) e as referências remotas em vermelho começando com `remotes/origin/...`.

### Material de apoio na Pi lib

!!! info "Leia antes de começar"
    [GitHub: Colaboração e Code Review](https://pijunior-ufmg.github.io/pi-lib/tools/github/): seção 4.1 (comandos de sincronização remota). O conteúdo de base fica na Pi lib; este módulo só traz o mínimo e o desafio.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
| --- | --- | --- | --- | --- |
| [Obtendo alterações de um repositório remoto - GitHub Docs](https://docs.github.com/pt/get-started/using-git/getting-changes-from-a-remote-repository) | documentação oficial | pt | 15 min | Entender a diferença técnica entre `fetch`, `pull` e `merge`. |
| [Enviando alterações para um repositório remoto - GitHub Docs](https://docs.github.com/pt/get-started/using-git/pushing-commits-to-a-remote-repository) | tutorial | pt | 10 min | Aprender o uso da flag `-u` e como lidar com erros de `push` rejeitado. |

### Estou pronto para o desafio?

* [ ] Entendo a equação fundamental: `git pull` = `git fetch` + `git merge`.
* [ ] Sei por que o GitHub bloqueia um `push` quando o servidor remoto está mais avançado que o meu computador.
* [ ] Sei como verificar quais branches existem no servidor remoto pelo terminal.

---

## 3. Desafio aberto

### Contexto

Você e outro trainee estão atualizando o registro de membros da equipe no repositório de treino. Você criou uma alteração local na sua branch, mas precisa garantir que seu ambiente está sincronizado com a nuvem antes de publicar seu trabalho para o restante da diretoria visualizar.

### Enunciado

A partir da `main` atualizada, crie uma branch de trabalho isolada, adicione uma linha com seu nome e trilha em um arquivo Markdown do projeto e registre esse commit localmente. Em seguida, publique essa nova branch no GitHub criando o vínculo de rastreamento entre o seu computador e a nuvem. Para praticar o fluxo de retorno, acesse a sua branch pelo site do GitHub, edite esse mesmo arquivo diretamente pelo navegador e salve um commit por lá; depois, volte ao terminal para buscar e inspecionar essa alteração sem mexer nos seus arquivos locais e, por fim, sincronize a sua máquina para incorporar a mudança sem perder nada.

### Requisitos e restrições

* Não faça commits diretamente na `main`; utilize uma branch dedicada (ex: `feature/sync-seu-nome`).
* Ao enviar a branch pela primeira vez, configure o upstream para que envios futuros exijam apenas `git push`.
* Demonstre o uso do `git fetch` para inspecionar a mudança feita na web antes de integrá-la com `git pull`.
* Tempo sugerido para o desafio: 20 minutos.

### Pistas

Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"

```
Antes de criar sua branch nova, garanta que a sua `main` local está idêntica à do GitHub executando um `git pull`.

```

??? tip "Pista 2: uma ferramenta ou conceito útil"

```
Para publicar uma branch que só existe no seu computador, a flag `-u` (ou `--set-upstream`) junto ao `git push origin` estabelece a ponte permanente com a nuvem.

```

??? tip "Pista 3: um ponto de atenção"

```
Após editar um arquivo pelo site do GitHub e rodar `git fetch` no terminal, o arquivo no seu editor não mudará imediatamente. Você pode comparar a diferença usando `git diff HEAD origin/<sua-branch>` antes de rodar o `git pull`.

```

### Critérios de pronto

O desafio está concluído quando:

* [ ] A sua branch aparece listada na interface web do GitHub no seletor de branches.
* [ ] O arquivo editado via navegador está devidamente sincronizado e visível no seu editor local.
* [ ] O comando `git status` exibe a mensagem *"Your branch is up to date with 'origin/...'"*.

---

## 4. Pergunta de pesquisa

### A pergunta

Por que o comando `git pull --rebase` é frequentemente recomendado por equipes de engenharia em vez do `git pull` padrão, e como ele evita a criação de commits de merge desnecessários na linha do tempo?

### Por que essa pergunta

Quando dois membros da Pi Júnior trabalham na mesma branch ao mesmo tempo, o `git pull` padrão polui o histórico com mensagens automáticas de *"Merge branch 'x' of github.com..."*. Saber manter o histórico linear facilita a leitura e a auditoria do código.

### Por onde começar (opcional)

* Palavras-chave para buscar: *git pull vs git pull rebase, manter historico linear git, rebase vs merge pull*.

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

**Onde entregar:** no seu fork deste repositório, em `entregas/<seu-nome>/github/modulo-02/`, por meio de um **Pull Request** para a `main` do repositório oficial.

- **Branch:** `feat/github-m02-<seu-nome>`
- **Título do PR e dos commits:** `feat(github-m02): descrição curta`
- **Nome da nota:** `docs/nota-m02.md`

### Evidências e estrutura de arquivos

!!! info "Onde a prática acontece"
    Issues, quadro Kanban e Pull Requests de treino ficam **no seu fork** (em *Settings → Features*, habilite *Issues* e *Projects* no fork). O PR de **entrega** é o único que vai para o repositório oficial, e altera somente a sua pasta em `entregas/`. Guarde na pasta de entrega as evidências em texto:

    - `branches.txt`: saída de `git branch -a` depois do `fetch`
    - `sincronizacao.txt`: saídas de `git fetch` e `git pull` do seu exercício

```text
entregas/<seu-nome>/github/modulo-02/
├── docs/
│   └── nota-m02.md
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
# Módulo 2 (GitHub): nota de [Seu Nome]

## Contexto
O que eu precisava resolver, em 2 ou 3 frases.

## O que eu fiz
As decisões principais, na ordem em que aconteceram, mostrando os comandos de push, fetch e pull utilizados.

## O que deu errado e como resolvi
Pelo menos um erro, dúvida ou beco sem saída que encontrei, e como saí dele.

## Resposta à pergunta de pesquisa
Minha resposta explicando o funcionamento do `git pull --rebase`.

**Fontes:**
- [Título da fonte](link)

## Como reproduzir
Passos sequenciais para publicar uma branch e sincronizar alterações remotas.

## Dúvidas que ficaram
O que ainda não está claro para mim sobre sincronização com a nuvem.
````

### Como a nota é avaliada

Veja a rubrica (funciona, entendimento, pesquisa, documentação e autonomia) em "Como a nota é avaliada", no `README.md` do repositório.

---

Links verificados em: 17/11/2026
