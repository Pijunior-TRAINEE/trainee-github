"""Calcula a média dos alunos de uma turma e diz quem foi aprovado."""
import csv
from pathlib import Path

NOTA_MINIMA = 7.0
ARQUIVO_NOTAS = Path(__file__).resolve().parent.parent / "data" / "notas.csv"


def calcular_media(notas):
    """Recebe uma lista de notas e devolve a média."""
    return sum(notas) / len(notas)


def esta_aprovado(media):
    """Um aluno é aprovado quando a média é maior ou igual à nota mínima."""
    return media >= NOTA_MINIMA


def ler_alunos(caminho):
    """Lê o arquivo CSV e devolve uma lista de (nome, [notas])."""
    alunos = []
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            notas = [float(linha["nota1"]), float(linha["nota2"]), float(linha["nota3"])]
            alunos.append((linha["nome"], notas))
    return alunos


def main():
    alunos = ler_alunos(ARQUIVO_NOTAS)
    aprovados = 0
    for nome, notas in alunos:
        media = calcular_media(notas)
        aprovado = esta_aprovado(media)
        aprovados += aprovado
        situacao = "Aprovado" if aprovado else "Reprovado"
        print(f"{nome}: média {media:.1f} - {situacao}")
    print(f"Aprovados: {aprovados} de {len(alunos)}")


if __name__ == "__main__":
    main()
