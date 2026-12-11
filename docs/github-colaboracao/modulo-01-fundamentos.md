---
titulo: "Módulo 1: Repositórios Remotos, Origin e Clonagem"
trilha: "github"
nivel: "iniciante"
tempo_estimado: "25 minutos"
pre_requisitos: "Trilha de Git (Módulos 1 ao 6)"
autor: "Pi Júnior"
revisor: "Equipe Técnica"
atualizado_em: "17/11/2026"
---

# Módulo 1: Repositórios Remotos, Origin e Clonagem

## Objetivos de aprendizagem

Ao final do módulo, o trainee será capaz de:

- Distinguir o papel do Git (local) e do GitHub (nuvem) no fluxo de trabalho da empresa.
- Compreender o conceito de repositório remoto e o funcionamento do apelido `origin`.
- Obter uma cópia funcional de um projeto da nuvem para a máquina local utilizando `git clone`.

---

## 1. Mapa do conceito

### O que é

Enquanto o Git é o motor que guarda o histórico de alterações no seu computador, o **GitHub** é o servidor na nuvem onde uma cópia oficial do projeto fica disponível para toda a equipe. Pense no Git como um editor de texto no seu computador com histórico de versões; o GitHub é a pasta compartilhada na nuvem onde o time inteiro guarda o documento oficial e discute mudanças. Os computadores dos colegas nunca conversam diretamente entre si: toda troca passa pelo **repositório remoto**, que recebe o apelido padrão de **`origin`**.

### Por que importa na Pi Júnior

Nos projetos de **web scraping** ou **dashboards** da Pi Júnior, o trabalho raramente é feito por uma única pessoa isolada. O GitHub garante três pilares essenciais: **cópia de segurança** (se o notebook de um membro estragar, o código está salvo na nuvem), **fonte única da verdade** (todos sabem onde está a versão oficial do programa) e **revisão** antes que qualquer código entre em produção.

### Como se conecta com o resto

- **Vem antes:** Trilha de Git Local (Módulos 1 ao 6).
- **Vem depois:** Módulo 2 (Sincronização com Push, Fetch e Pull).

### Vocabulário-chave

| Termo | O que significa (em uma linha) |
| :--- | :--- |
| **Repositório Remoto** | Uma cópia completa do projeto hospedada em um servidor na internet (como o GitHub). |
| **origin** | O apelido padrão dado pelo Git para o endereço (URL) do repositório remoto principal. |
| **git clone** | Comando que baixa um projeto inteiro da nuvem, cria a pasta local e configura o `origin`. |
| **Autenticação (SSH/Token)** | Credencial segura que substitui a senha comum para permitir que seu terminal envie código ao GitHub. |

---

## 2. Mínimo para começar

### O essencial

- **Clonagem:** `git clone <url>` (Baixa o projeto da nuvem pela primeira vez com todo o seu histórico).
- **Inspeção de Remotos:** `git remote -v` (Lista os endereços remotos configurados para busca e envio).
- **Conexão Manual:** `git remote add origin <url>` (Conecta uma pasta local já existente a um repositório vazio no GitHub).
- **Autenticação:** O GitHub não aceita mais senhas de conta no terminal; exige Token (PAT), chave SSH ou Gerenciador de Credenciais.

### Preparação do ambiente

Certifique-se de que possui uma conta ativa no GitHub e que a autenticação no seu terminal está configurada (via Git Credential Manager no Windows ou chave SSH no Linux/Mac). Consulte a [documentação oficial de autenticação do GitHub](https://docs.github.com/pt/get-started/getting-started-with-git/about-remote-repositories).

Para conferir que o Git está pronto para conversar com a nuvem, execute no terminal:

```bash
git config --list

```

O resultado deve exibir o seu `user.name` e `user.email` cadastrados na mesma conta do GitHub.

### Material de apoio na Pi lib

!!! info "Leia antes de começar"
    [GitHub: Colaboração e Code Review](https://pijunior-ufmg.github.io/pi-lib/tools/github/): seções 3.1 e 3.2 (autenticação, clone e remotos). O conteúdo de base fica na Pi lib; este módulo só traz o mínimo e o desafio.

### Referências curadas

| Recurso | Tipo | Idioma | Tempo | O que aproveitar |
| --- | --- | --- | --- | --- |
| [Sobre repositórios remotos - GitHub Docs](https://docs.github.com/pt/get-started/getting-started-with-git/about-remote-repositories) | documentação oficial | pt | 10 min | Ler as seções sobre clonagem e gerenciamento de URLs remotas. |
| [Como clonar um repositório - GitHub Docs](https://docs.github.com/pt/repositories/creating-and-managing-repositories/cloning-a-repository) | tutorial | pt | 10 min | Passo a passo prático de como copiar a URL HTTPS/SSH e rodar o `clone`. |

### Estou pronto para o desafio?

* [ ] Consigo explicar com minhas palavras por que meu computador e o do meu colega não se comunicam diretamente.
* [ ] Meu Git local está configurado com o mesmo e-mail da minha conta do GitHub.
* [ ] Sei onde encontrar a URL de clonagem de um repositório na interface do GitHub.

---

## 3. Desafio aberto

### Contexto

Você acabou de ser alocado na equipe de desenvolvimento da Pi Júnior e precisa configurar seu ambiente local para começar a trabalhar nos entregáveis do trainee. O repositório oficial desta trilha (`Pijunior-TRAINEE/trainee-github`) está na organização da empresa no GitHub. Como você ainda não tem permissão de escrita nele, o trabalho acontece em uma cópia sua, o **fork**, que você traz para a sua máquina.

### Enunciado

Crie um **fork** do repositório deste módulo (`Pijunior-TRAINEE/trainee-github`) na sua conta e obtenha uma cópia local **do seu fork** no seu computador. Verifique se o remoto `origin` aponta para o seu fork, adicione o repositório oficial como `upstream` e confirme que o histórico de commits anteriores veio junto com o download. Por fim, explore o diretório baixado para identificar os arquivos atuais e as branches existentes no projeto.

### Requisitos e restrições

- O repositório clonado deve ser o **seu fork** de `Pijunior-TRAINEE/trainee-github`, e o repositório oficial deve estar configurado como `upstream`.
- O diretório clonado não deve ser criado dentro de outro repositório Git já existente no seu computador.
- É obrigatório utilizar o terminal para realizar a clonagem e as inspeções (não baixe o arquivo `.zip` pelo navegador).
- Tempo sugerido para o desafio: 20 minutos.

### Pistas

Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"

    Navegue pelo terminal até a pasta onde você costuma guardar seus projetos antes de executar o comando de download, pois ele criará uma nova subpasta chamada `trainee-github` automaticamente.

??? tip "Pista 2: uma ferramenta ou conceito útil"

    Na página principal do repositório oficial, use o botão **Fork**. Depois, na página do **seu fork**, clique no botão verde `<> Code` para copiar a URL de clonagem (HTTPS ou SSH). O `upstream` é adicionado com `git remote add`.

??? tip "Pista 3: um ponto de atenção"

    Se o comando retornar erro de acesso negado, confira se o seu terminal está autenticado. Se não conseguir criar o fork, confirme com a liderança se o repositório oficial exige que sua conta seja adicionada à organização.

### Critérios de pronto

O desafio está concluído quando:

- [ ] A pasta `trainee-github` existe no seu computador e contém a pasta oculta `.git`.
- [ ] O comando `git remote -v` mostra `origin` apontando para o **seu fork** e `upstream` apontando para `Pijunior-TRAINEE/trainee-github` (fetch e push em cada um).
- [ ] O comando `git log --oneline` exibe o histórico de commits do repositório desde a sua criação.

---
## 4. Pergunta de pesquisa

### A pergunta

Quais são as principais diferenças práticas e de segurança entre clonar um repositório via **HTTPS** (com Token/Credential Manager) e via **SSH**, e por que muitos desenvolvedores preferem configurar chaves SSH em suas máquinas de trabalho?

### Por que essa pergunta

Ao configurar o ambiente de desenvolvimento na Pi Júnior, você precisará escolher um método de autenticação que evite bloqueios de permissão na hora de enviar código para os clientes.

### Por onde começar (opcional)

* Palavras-chave para buscar: *git clone https vs ssh, vantagens chave ssh github, autenticação github git*.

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

**Onde entregar:** no seu fork deste repositório, em `entregas/<seu-nome>/github/modulo-01/`, por meio de um **Pull Request** para a `main` do repositório oficial.

- **Branch:** `feat/github-m01-<seu-nome>`
- **Título do PR e dos commits:** `feat(github-m01): descrição curta`
- **Nome da nota:** `docs/nota-m01.md`

### Evidências e estrutura de arquivos

!!! info "Onde a prática acontece"
    Issues, quadro Kanban e Pull Requests de treino ficam **no seu fork** (em *Settings → Features*, habilite *Issues* e *Projects* no fork). O PR de **entrega** é o único que vai para o repositório oficial, e altera somente a sua pasta em `entregas/`. Guarde na pasta de entrega as evidências em texto:

    - `remotes.txt`: saída de `git remote -v` (com `origin` e `upstream`)
    - `historico.txt`: saída de `git log --oneline -n 5`

```text
entregas/<seu-nome>/github/modulo-01/
├── docs/
│   └── nota-m01.md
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
# Módulo 1 (GitHub): nota de [Seu Nome]

## Contexto
O que eu precisava resolver, em 2 ou 3 frases.

## O que eu fiz
As decisões principais, na ordem em que aconteceram, incluindo os comandos `git clone`, `git remote -v` e suas saídas.

## O que deu errado e como resolvi
Pelo menos um erro, dúvida ou beco sem saída que encontrei, e como saí dele.

## Resposta à pergunta de pesquisa
Minha resposta comparando HTTPS e SSH, com minhas palavras.

**Fontes:**
- [Título da fonte](link)

## Como reproduzir
Passos para outra pessoa conseguir repetir a clonagem e verificação do remoto.

## Dúvidas que ficaram
O que ainda não está claro para mim sobre repositórios remotos.
````

### Como a nota é avaliada

Veja a rubrica (funciona, entendimento, pesquisa, documentação e autonomia) em "Como a nota é avaliada", no `README.md` do repositório.

---

Links verificados em: 17/11/2026
