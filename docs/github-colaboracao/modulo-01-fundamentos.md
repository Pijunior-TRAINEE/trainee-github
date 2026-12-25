---
titulo: "Repositórios remotos: fork, origin e clone"
trilha: "github"
nivel: "iniciante"
tempo_estimado: "25 minutos"
pre_requisitos: "Trilha de Git"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "25/12/2026"
---

# Repositórios remotos: fork, origin e clone

Ao final, você diferencia Git (no seu computador) de GitHub (na nuvem), entende o que são `origin` e `upstream` e traz um projeto para a sua máquina. Vem depois da trilha de [Git](https://pijunior-trainee.github.io/trainee-git/); o próximo é [Sincronização](modulo-02-sincronizacao.md).

**Tempo:** cerca de 45 min, sem contar a nota e a entrega: 5 nesta página, 20 nas leituras indicadas e 20 no desafio.

## 1. O mapa

O Git guarda o histórico no seu computador. O **GitHub** é a pasta compartilhada na nuvem onde o time guarda a versão oficial e discute mudanças. O seu computador e o do seu colega nunca conversam direto: tudo passa pelo **repositório remoto**.

```mermaid
flowchart TB
    U[upstream<br/>repositório oficial] -- fork --> O[origin<br/>o seu fork, na sua conta]
    O -- git clone --> L[A pasta no<br/>seu computador]
    L -- git push --> O
    O -- Pull Request --> U
```

| Termo | O que é |
|---|---|
| Repositório remoto | A cópia do projeto que fica na internet, como no GitHub. |
| Fork | A sua cópia do repositório oficial, na sua conta. Você precisa dela porque não tem permissão de escrita no oficial. |
| `origin` | O apelido do remoto principal. No trainee, é o **seu fork**. |
| `upstream` | O apelido do repositório **oficial**, de onde vêm as novidades. |
| `git clone` | Baixa o projeto inteiro, com o histórico, e já configura o `origin`. |
| Chave SSH | A credencial que substitui a senha no terminal. Você criou a sua no nivelamento. O GitHub não aceita a senha da conta no terminal; as alternativas são um token (PAT) ou um gerenciador de credenciais. |

!!! info "Na Pi Júnior"
    Em projetos de scraping ou dashboards, quase ninguém trabalha sozinho. O GitHub garante três coisas: **cópia de segurança**, se um notebook estragar; **uma versão oficial**, que todos sabem onde está; e **revisão** antes de o código chegar ao cliente.

## 2. Na prática

**Crie o seu fork** na página do repositório oficial:

![Página de um repositório no GitHub com o botão Fork marcado](../assets/github/gh-01-fork.png)

![Tela Create a new fork: a sua conta em Owner e o botão Create fork](../assets/github/gh-02-criar-fork.png)

**Copie o endereço SSH**, agora na página do **seu fork**, pelo botão verde **Code**:

![Menu do botão Code com a aba SSH e o botão de copiar marcados](../assets/github/gh-03-copiar-ssh.png)

**Clone e confira os remotos:**

![Terminal: git clone do fork, git remote add upstream e git remote -v com origin e upstream](../assets/github/gh-04-clone-remotes.png)

| Quero | Comando |
|---|---|
| Baixar um projeto pela primeira vez | `git clone <endereço>` |
| Ver os remotos configurados | `git remote -v` |
| Apontar para o repositório oficial | `git remote add upstream <endereço>` |
| Ligar uma pasta que já existe a um repositório vazio | `git remote add origin <endereço>` |

**Teste:** `ssh -T git@github.com` deve responder com o seu usuário, e `git config --list` deve mostrar o mesmo e-mail da sua conta do GitHub.

**Leia:** as seções 3.1 e 3.2 de [GitHub: Colaboração e Code Review, na Pi lib](https://pijunior-ufmg.github.io/pi-lib/tools/github/#31-conexao-com-o-github) (conexão, clone e remotos); [Sobre repositórios remotos](https://docs.github.com/pt/get-started/getting-started-with-git/about-remote-repositories), nas partes de clonagem e endereços (10 min); e [Como clonar um repositório](https://docs.github.com/pt/repositories/creating-and-managing-repositories/cloning-a-repository) (10 min).

### Pronto para o desafio?

- [ ] Consigo explicar por que o meu computador e o do meu colega não conversam direto.
- [ ] O meu Git usa o mesmo e-mail da minha conta do GitHub.
- [ ] Sei onde encontrar o endereço de clonagem na página do repositório.

## 3. Desafio: traga a trilha para a sua máquina

Você entrou na equipe e precisa do repositório `Pijunior-TRAINEE/trainee-github` no seu computador para entregar os módulos.

1. Crie um fork dele na sua conta.
2. Clone **o seu fork**, pelo terminal. Não vale baixar o `.zip`.
3. Confira que o `origin` aponta para o seu fork e adicione o oficial como `upstream`.
4. Confirme que o histórico de commits veio junto e veja quais arquivos e branches existem.

A pasta não pode ficar dentro de outro repositório Git.

**Tempo sugerido:** 20 min. Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"
    No terminal, vá primeiro para a pasta onde guarda seus projetos (`~/projetos`). O clone cria uma subpasta `trainee-github` sozinho.

??? tip "Pista 2: um conceito útil"
    O fork se cria na página do repositório **oficial**; o endereço de clonagem se copia na página do **seu fork**. O `upstream` entra com `git remote add`.

??? tip "Pista 3: um ponto de atenção"
    Deu acesso negado? Confira a chave SSH. Não conseguiu criar o fork? Pergunte à liderança se a sua conta precisa ser adicionada à organização.

## 4. Pergunta de pesquisa

Quais são as diferenças práticas e de segurança entre clonar por **HTTPS** (com token ou gerenciador de credenciais) e por **SSH**, e por que tanta gente prefere a chave SSH na máquina de trabalho? Você precisa de um método que não trave na hora de enviar código. Responda em 3 a 6 linhas na nota, com as fontes e, se puder, como testou na prática. Para buscar: *git clone https vs ssh*, *vantagens chave ssh github*, *autenticação github git*.

## 5. Entrega

A entrega vai em `entregas/<seu-nome>/github/modulo-01/`, com a nota em `docs/nota-m01.md` e, em `entregaveis/`:

- `remotes.txt`: saída de `git remote -v`, com `origin` e `upstream`;
- `historico.txt`: saída de `git log --oneline -n 5`.

Branch, título do PR, modelo da nota e critérios estão em [como entregar](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Um exemplo do que contar na nota: "clonei o repositório oficial em vez do meu fork; o `git remote -v` mostrava `Pijunior-TRAINEE` no `origin`".

- [ ] A pasta `trainee-github` existe no meu computador e tem a pasta oculta `.git`.
- [ ] O `git remote -v` mostra `origin` no **meu fork** e `upstream` em `Pijunior-TRAINEE/trainee-github`, com *fetch* e *push* em cada um.
- [ ] O `git log --oneline` mostra o histórico desde a criação do repositório.
