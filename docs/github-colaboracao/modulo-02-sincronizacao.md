---
titulo: "Sincronização: push, fetch e pull"
trilha: "github"
nivel: "iniciante"
tempo_estimado: "30 minutos"
pre_requisitos: "[Módulo 1](modulo-01-fundamentos.md)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "25/12/2026"
---

# Sincronização: push, fetch e pull

Ao final, você envia o seu trabalho com `git push`, espia novidades com `git fetch`, atualiza com `git pull` e resolve o erro *fetch first*. Vem depois de [Repositórios remotos](modulo-01-fundamentos.md); o próximo é [Issues e quadro](modulo-03-gestao-de-tarefas.md).

**Tempo:** cerca de 50 min, sem contar a nota e a entrega: 5 nesta página, 25 nas leituras indicadas e 20 no desafio.

## 1. O mapa

Clonar acontece uma vez. No dia a dia, são três movimentos: **empurrar**, **espiar** e **puxar**.

```mermaid
flowchart TB
    G[GitHub<br/>a versão na nuvem] -- git fetch: só espia --> M[origin/main<br/>a lembrança no seu computador]
    M -- merge --> A[Seus arquivos]
    G -- git pull: espia e já junta --> A
    A -- git push: envia os commits --> G
```

| Termo | O que é |
|---|---|
| `git push` | Envia os seus commits para o GitHub. |
| `git fetch` | Baixa as informações novas, **sem mexer** nos seus arquivos. |
| `git pull` | É um `fetch` seguido de um `merge`: atualiza os seus arquivos. |
| `origin/main` | A lembrança de como estava a `main` do GitHub na última conversa. |
| *fetch first* | O GitHub recusou o seu envio porque há commits lá que você ainda não baixou. |

!!! info "Na Pi Júnior"
    Em times de chatbots ou agentes de IA, várias pessoas enviam código ao longo do dia. Quem começa sem puxar as novidades, ou tenta enviar por cima do colega, é bloqueado para proteger o histórico. Dominar esse ciclo evita perda de código e conflitos à toa.

## 2. Na prática

**Primeiro envio de uma branch.** O `-u` cria o vínculo; depois basta `git push`:

![Terminal: git push -u origin envia a branch, que passa a existir no GitHub](../assets/github/gh-05-push.png)

**Espie antes de puxar.** O `git status` conta quantos commits você tem a menos:

![Terminal: git fetch e git status avisando que a branch está 1 commit atrás](../assets/github/gh-07-fetch.png)

**Se o envio for recusado,** não force. Puxe as novidades e envie de novo:

![Terminal: git push recusado com fetch first e a dica de rodar git pull](../assets/github/gh-06-push-recusado.png)

| Quero | Comando |
|---|---|
| Enviar uma branch pela primeira vez | `git push -u origin <branch>` |
| Enviar os próximos commits | `git push` |
| Espiar novidades | `git fetch` |
| Comparar antes de juntar | `git diff HEAD origin/<branch>` |
| Atualizar os meus arquivos | `git pull` |
| Ver branches daqui e da nuvem | `git branch -a` |

**Teste:** na pasta `trainee-github`, sem alterações pendentes, rode `git branch -a`. As branches da nuvem aparecem em vermelho e começam com `remotes/origin/`.

**Leia:** a seção 4.1 de [GitHub: Colaboração e Code Review, na Pi lib](https://pijunior-ufmg.github.io/pi-lib/tools/github/#41-comandos-de-sincronizacao-remota); [Obtendo alterações de um repositório remoto](https://docs.github.com/pt/get-started/using-git/getting-changes-from-a-remote-repository), para a diferença entre `fetch`, `pull` e `merge` (15 min); e [Enviando alterações](https://docs.github.com/pt/get-started/using-git/pushing-commits-to-a-remote-repository), para o `-u` e o envio recusado (10 min).

### Pronto para o desafio?

- [ ] Entendo que `git pull` = `git fetch` + `git merge`.
- [ ] Sei por que o GitHub recusa um `push` quando está mais avançado que o meu computador.
- [ ] Sei ver, pelo terminal, quais branches existem no GitHub.

## 3. Desafio: ida e volta

Você e outro trainee estão atualizando a lista de membros da equipe. Antes de publicar, o seu computador precisa estar em dia com a nuvem.

1. A partir da `main` atualizada, crie uma branch, como `feature/sync-seu-nome`. Nunca faça commit direto na `main`.
2. Adicione uma linha com o seu nome e a sua trilha em um arquivo Markdown do projeto e faça o commit.
3. Publique a branch no seu fork, criando o vínculo para os próximos envios.
4. No site do GitHub, abra o mesmo arquivo **na sua branch**, edite pelo navegador e salve um commit por lá.
5. No terminal, busque a novidade com `git fetch` e veja o que mudou **antes** de juntar. Depois, atualize com `git pull`.

![Página de um arquivo no GitHub com o lápis de edição marcado](../assets/github/gh-08-editar-no-site.png)

**Tempo sugerido:** 20 min. Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"
    Antes de criar a branch, deixe a sua `main` igual à do GitHub com um `git pull`.

??? tip "Pista 2: um conceito útil"
    Para publicar uma branch que só existe no seu computador, use o `-u` (ou `--set-upstream`) junto com `git push origin`.

??? tip "Pista 3: um ponto de atenção"
    Depois do `git fetch`, o arquivo no seu editor **não** muda. Compare com `git diff HEAD origin/<sua-branch>` antes do `git pull`.

## 4. Pergunta de pesquisa

Por que muitas equipes recomendam `git pull --rebase` em vez do `git pull` padrão, e como ele evita commits de merge desnecessários? Quando duas pessoas trabalham na mesma branch, o `git pull` padrão enche o histórico de mensagens *"Merge branch 'x' of github.com..."*; um histórico linear é mais fácil de ler e auditar. Responda em 3 a 6 linhas na nota, com as fontes e, se puder, como testou na prática. Para buscar: *git pull vs git pull rebase*, *manter histórico linear git*, *rebase vs merge pull*.

## 5. Entrega

A entrega vai em `entregas/<seu-nome>/github/modulo-02/`, com a nota em `docs/nota-m02.md` e, em `entregaveis/`:

- `branches.txt`: saída de `git branch -a` depois do `fetch`;
- `sincronizacao.txt`: saídas do `git fetch` e do `git pull` do exercício.

Branch, título do PR, modelo da nota e critérios estão em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Um exemplo do que contar na nota: "o meu `push` foi recusado com *fetch first*; eu tinha editado pelo site; rodei `git pull` e enviei de novo".

- [ ] A minha branch aparece no seletor de branches do GitHub.
- [ ] A edição feita no navegador aparece no meu editor.
- [ ] O `git status` mostra *Your branch is up to date with 'origin/...'*.
