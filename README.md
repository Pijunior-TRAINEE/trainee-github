# trainee-github

Material didático (MkDocs, tema Material) e repositório de entregas do Programa de Trainee da diretoria de Projetos da **Pi Júnior UFMG**, trilha de **GitHub e Colaboração**.

Este repositório concentra o trabalho colaborativo no GitHub: repositórios remotos, sincronização, issues e Kanban, Pull Requests e code review.

Acesse o conteúdo formatado online: **[trainee-github](https://pijunior-trainee.github.io/trainee-github/).**

---

## Como entregar suas atividades (Fluxo de Fork + Pull Request)

Você **não** deve alterar os arquivos dentro de `docs/` (material didático). Todas as suas entregas ficam isoladas na sua pasta pessoal em `entregas/`.

O passo a passo com prints, o modelo da nota e os critérios estão em [**como entregar**](https://pijunior-ufmg.github.io/pi-lib/tools/como-entregar/). Abaixo vai o resumo. Primeira vez com fork e Pull Request? Faça antes o [pi-treino](https://github.com/Pijunior-TRAINEE/pi-treino).

### Padrão de entregas

| Item | Padrão |
|---|---|
| Pasta | `entregas/<seu-nome>/github/modulo-0X/` |
| Nota | `docs/nota-m0X.md` |
| Branch | `feat/github-m0X-<seu-nome>` |
| Commit e título do PR | `feat(github-m0X): descrição curta` |
| Ambiente Python | `uv`, Python `>=3.12` |

`<seu-nome>` é `nome-sobrenome`, em minúsculas e sem acentos.

### Passo a passo

1. **Faça um Fork** deste repositório para a sua conta pessoal do GitHub.
2. **Clone o seu fork**, uma vez só, e aponte para o repositório oficial. A cada módulo, crie a branch a partir dele:

   ```bash
   git clone git@github.com:<seu-usuario>/trainee-github.git
   cd trainee-github
   git remote add upstream git@github.com:Pijunior-TRAINEE/trainee-github.git
   git fetch upstream
   git switch -c feat/github-m01-<seu-nome> upstream/main
   ```

3. **Crie a estrutura da sua entrega** dentro de `entregas/<seu-nome>/github/modulo-0X/`:

   ```text
   entregas/<seu-nome>/github/modulo-0X/
   ├── docs/nota-m0X.md          # Nota em Markdown com reflexão e resposta de pesquisa
   ├── src/                      # Código ou notebooks (só se o desafio tiver código)
   ├── entregaveis/              # Artefatos, diagnósticos, prints ou exports
   ├── pyproject.toml            # Dependências com uv (só se houver código Python)
   └── README.md                 # Como reproduzir a entrega
   ```

4. **Commit e Push** seguindo Conventional Commits:

   ```bash
   git add entregas/<seu-nome>/
   git commit -m "feat(github-m01): adiciona entrega do módulo 01"
   git push -u origin feat/github-m01-<seu-nome>
   ```

5. **Abra um Pull Request** da sua branch para a `main` do repositório oficial da Pi Júnior, preenchendo o template de PR.

> O entregável é **criado por você**: não há arquivo pronto para baixar.
> **Nunca crie uma pasta `.git` dentro da sua entrega** (gera um submódulo quebrado no PR). Se o desafio pedir um
> histórico Git, registre-o na nota (saída de `git log --graph --oneline --all`) ou publique o repositório à parte e
> coloque o link na nota.

### Como a nota é avaliada

| Critério | Em desenvolvimento | Adequado | Excelente |
|---|---|---|---|
| **Funciona** | Não atende aos critérios de pronto | Atende aos critérios de pronto | Atende e trata casos especiais |
| **Entendimento** | Descreve *o que* fez | Explica *por que* fez | Compara alternativas e justifica a escolha |
| **Pesquisa** | Sem fontes ou fontes fracas | Fontes relevantes citadas | Fontes variadas, comparadas e testadas |
| **Documentação** | Difícil de reproduzir | Outra pessoa consegue reproduzir | Clara, organizada e com erros e aprendizados |
| **Autonomia** | Dependeu de ajuda para avançar | Pediu ajuda depois de tentar e registrar o que tentou | Resolveu sozinho e ajudou outros |

### Rodar a documentação localmente (com uv)

```bash
uv sync
uv run mkdocs serve
```

O site abre em `http://127.0.0.1:8000`. Para validar o build exatamente como a CI faz:

```bash
uv run mkdocs build --strict
```

### Material de apoio

O conteúdo de base (Git, GitHub, Python, lógica, `uv`, Docker, MkDocs…) fica na [**Pi lib**](https://pijunior-ufmg.github.io/pi-lib/). Cada módulo indica, em **Leia**, o que ver antes do desafio.

---

### Estrutura do repositório

```text
.
├── .github/                  # Workflows de CI/Pages e template de Pull Request (entregas)
├── docs/                     # Material didático publicado no GitHub Pages (não alterar nas entregas)
│   ├── index.md
│   ├── assets/               # Prints usados nos módulos
│   └── github-colaboracao/   # GitHub e Colaboração (módulos 01 a 06)
├── entregas/                 # Exclusivo para as entregas dos trainees via Fork + PR
│   └── .gitkeep
├── interno/                  # Material da equipe (não publicado no site)
│   ├── template-modulo-pi.md # Template para escrever módulos
│   ├── checklist-modulo.md   # Checklist de PR para autores de módulo
│   ├── pendencias.md         # Pendências antes de publicar
│   └── respostas-pesquisa.md # Respostas esperadas (arquivo local, ignorado pelo Git)
├── mkdocs.yml                # Configuração do MkDocs
├── pyproject.toml            # Dependências e configuração do projeto (uv)
├── uv.lock                   # Lockfile determinístico do uv
└── README.md
```

> **`interno/` é material da equipe.** Não é publicado pelo MkDocs. Apenas `respostas-pesquisa.md` (gabarito) é ignorado pelo Git e **nunca** deve ser commitado.
