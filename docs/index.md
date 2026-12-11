# Trainee GitHub: Versionamento Colaborativo e Fluxo de Trabalho

Bem-vindo ao trainee de GitHub e Colaboração da diretoria de Projetos da Pi Júnior. O objetivo não é te fazer decorar cada botão da plataforma, e sim ajudar você a ser uma pessoa investigativa, autodidata e inovadora, que domina o fluxo colaborativo e aprende ferramentas novas por conta própria.

### Como cada módulo funciona

Todo módulo tem o mesmo formato, para você aprender a aprender e não apenas a seguir instruções:

1. **Mapa do conceito:** o que é e por que importa na Pi Júnior.
2. **Mínimo para começar:** só o essencial, com referências curadas.
3. **Desafio aberto:** enunciado com pistas, sem solução passo a passo.
4. **Pergunta de pesquisa:** um ponto a ser descoberto de forma independente.
5. **Entregável documentado:** uma nota curta de aprendizado, versionada no repositório e entregue por Pull Request.

### Escada de ajuda

Ao travar, percorra a escada na ordem e registre suas dúvidas:

1. Documentação oficial da ferramenta (GitHub Docs e Git SCM).
2. Busca na web e issues do projeto.
3. IA como tutor, explicitando o que foi feito e por quê.
4. Colegas de turma.
5. Mentor designado.

### Material de apoio na Pi lib

O conteúdo de base usado nas trilhas (Git, GitHub, Python, lógica, `uv`, Docker, MkDocs, entre outros) fica na
[**Pi lib**](https://pijunior-ufmg.github.io/pi-lib/), a base de conhecimento da Pi Júnior. Cada módulo indica,
em "Material de apoio na Pi lib", o que ler antes de começar o desafio.

## Como entregar

Cada módulo rende um **entregável que você mesmo cria**: não há arquivo pronto para baixar. A entrega vai para uma pasta
própria dentro de `entregas/`, no seu fork do repositório:

```text
entregas/<seu-nome>/github/modulo-0X/
├── docs/nota-m0X.md          # sua nota de aprendizado (você cria)
├── src/                      # código ou notebooks, se o desafio tiver
├── entregaveis/              # evidências, artefatos, prints ou exports
├── pyproject.toml            # dependências com uv, se houver código Python
└── README.md                 # como reproduzir a entrega
```

- **Branch:** `feat/github-m0X-<seu-nome>`
- **Commits e título do PR:** `feat(github-m0X): descrição curta`
- **Nunca edite** os arquivos de `docs/` e nunca crie `.git` dentro da sua pasta de entrega.
- O passo a passo de Fork, commit e Pull Request está no `README.md` do repositório.

## Por onde começar

- [GitHub e Colaboração](github-colaboracao/index.md)