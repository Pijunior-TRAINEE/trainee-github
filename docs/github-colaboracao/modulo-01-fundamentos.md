---
titulo: "Módulo 1: Repositórios Remotos, Origin e Clonagem"
trilha: "git hub"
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

Você acabou de ser alocado na equipe de desenvolvimento da Pi Júnior e precisa configurar seu ambiente local para começar a trabalhar nos entregáveis do trainee. O repositório oficial desta trilha (`Pijunior-TRAINEE/trainee-github`) já está hospedado na organização da empresa no GitHub, e você precisa trazê-lo para a sua máquina para inspecionar sua estrutura e histórico.

### Enunciado

Obtenha uma cópia local do próprio repositório deste módulo (`Pijunior-TRAINEE/trainee-github`) diretamente para o seu computador. Verifique se a conexão com o servidor remoto está devidamente apontada para a URL oficial da organização sob o apelido `origin` e confirme que o histórico de commits anteriores veio junto com o download. Por fim, explore o diretório baixado para identificar os arquivos atuais e as branches existentes no projeto.

### Requisitos e restrições

- O repositório alvo da clonagem deve ser obrigatoriamente o `Pijunior-TRAINEE/trainee-github`.
- O diretório clonado não deve ser criado dentro de outro repositório Git já existente no seu computador.
- É obrigatório utilizar o terminal para realizar a clonagem e as inspeções (não baixe o arquivo `.zip` pelo navegador).
- Tempo sugerido: 20 minutos.

### Pistas

Abra uma pista por vez, só quando estiver realmente travado.

??? tip "Pista 1: por onde começar"

    Navegue pelo terminal até a pasta onde você costuma guardar seus projetos antes de executar o comando de download, pois ele criará uma nova subpasta chamada `trainee-github` automaticamente.

??? tip "Pista 2: uma ferramenta ou conceito útil"

    Na página principal do repositório `Pijunior-TRAINEE/trainee-github` no navegador, clique no botão verde `<> Code` para copiar a URL exata de clonagem (HTTPS ou SSH).

??? tip "Pista 3: um ponto de atenção"

    Como este é um repositório privado da organização, certifique-se de que sua conta do GitHub já foi adicionada como colaboradora e que seu terminal está devidamente autenticado, caso contrário o comando retornará erro de acesso negado.

### Critérios de pronto

O desafio está concluído quando:

- [ ] A pasta `trainee-github` existe no seu computador e contém a pasta oculta `.git`.
- [ ] O comando `git remote -v` retorna duas linhas (fetch e push) apontando para `Pijunior-TRAINEE/trainee-github` sob o nome `origin`.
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

1. Evidência da clonagem e inspeção (prints ou saída do terminal documentados).
2. Uma **nota em Markdown** com o modelo abaixo.

**Onde entregar:** na pasta `entregas/<seu-nome>/github-colaboracao/modulo-01/`, por meio de um **Pull Request** (ou commit na branch de entrega combinada).

**Nome do arquivo:** `docs/nota-m01-<seu-nome>.md`

### Estrutura de arquivos sugerida

```text
.
├── docs/
│   └── nota-m01-<seu-nome>.md
├── src/
│   └── .gitkeep
├── entregaveis/
│   └── .gitkeep
└── README.md

```

### Modelo da nota

```markdown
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

```

---

Links verificados em: 17/11/2026

