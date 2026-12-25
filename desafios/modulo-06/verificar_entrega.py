"""Verificador do desafio do Módulo 6 (GitHub e Colaboração).

Uso (a partir da raiz do repositório):
    python3 desafios/modulo-06/verificar_entrega.py entregas/<seu-nome>/github/modulo-06/projeto-organizado

Confere a estrutura do projeto organizado, a ausência de arquivos que não devem
ser entregues, o `.gitignore`, o README e se os dois comandos do desafio funcionam.
Usa apenas a biblioteca padrão do Python.
"""
import subprocess
import sys
from pathlib import Path

REQUIRED_FILES = [
    "src/calcular_aprovacao.py",
    "tests/test_calculo.py",
    "data/notas.csv",
    ".gitignore",
    "README.md",
]
FORBIDDEN_PATTERNS = ["anotacoes*", "rascunho*", "*.log", "__pycache__"]  # .env falso é permitido: o .gitignore o bloqueia
GITIGNORE_RULES = [".env", "*.log", "__pycache__/"]
COMMANDS = [
    ([sys.executable, "src/calcular_aprovacao.py"], "python3 src/calcular_aprovacao.py"),
    ([sys.executable, "-m", "unittest", "discover", "-s", "tests"], "python3 -m unittest discover -s tests"),
]


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2

    root = Path(sys.argv[1])
    problems = []

    if not root.is_dir():
        print(f"ERRO: pasta não encontrada: {root}")
        return 1

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            problems.append(f"falta o arquivo obrigatório: {rel}")

    for pattern in FORBIDDEN_PATTERNS:
        for found in root.rglob(pattern):
            # __pycache__ gerado ao rodar o verificador é ignorado pelo .gitignore, mas avisamos
            problems.append(f"arquivo que não deve ser entregue: {found.relative_to(root)}")

    gitignore = root / ".gitignore"
    if gitignore.is_file():
        lines = {line.strip() for line in gitignore.read_text(encoding="utf-8").splitlines()}
        for rule in GITIGNORE_RULES:
            if rule not in lines and rule.rstrip("/") not in lines:
                problems.append(f".gitignore não bloqueia: {rule}")

    readme = root / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        for _, shown in COMMANDS:
            if shown not in text:
                problems.append(f"README.md não documenta o comando: {shown}")

    if not problems:
        for cmd, shown in COMMANDS:
            result = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
            if result.returncode != 0:
                problems.append(f"o comando falhou: {shown}")
                detail = (result.stderr or result.stdout).strip().splitlines()[-3:]
                problems.extend(f"    {line}" for line in detail)
        # remove __pycache__ criado pela própria verificação
        for cache in root.rglob("__pycache__"):
            for item in cache.iterdir():
                item.unlink()
            cache.rmdir()

    if problems:
        print("Problemas encontrados:")
        for item in problems:
            print(f"  - {item}")
        print("RESULTADO: ainda há ajustes a fazer.")
        return 1

    print("RESULTADO: projeto organizado corretamente.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
