import os
import sys

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _pasta in ("Tiago_Ribeiro", "Vitor Amorim"):
    _caminho = os.path.join(_BASE_DIR, _pasta)
    if _caminho not in sys.path:
        sys.path.append(_caminho)

from T2 import formatar_matriz
from T5 import formatar_estatisticas, nivel_risco


def simbolo_relatorio(valor):
    #Converte o valor da célula no símbolo especial do relatório (Tarefa 13).
    nivel = nivel_risco(valor)
    if nivel == "L":
        return "."
    if nivel == "M":
        return ":"
    if nivel == "H":
        return "+"
    if nivel == "V":
        return "*"
    if nivel == "X":
        return "#"
    return "~"  # Não combustível (-1)


def formatar_mapa_simbolos(matriz):
    # Devolve o mapa de símbolos (. : + * # ~) como string.
    linhas_texto = []
    r = 0
    while r < len(matriz):
        simbolos = []
        c = 0
        while c < len(matriz[r]):
            simbolos.append(simbolo_relatorio(matriz[r][c]))
            c += 1
        linhas_texto.append(" ".join(simbolos))
        r += 1
    return "\n".join(linhas_texto)


def tarefa_report_file(cabecalho, matriz):
    # Interface da Tarefa 13: pede o nome do ficheiro e grava o relatório completo.
    nome_ficheiro = input("Report file name: ").strip()
    if nome_ficheiro == "":
        print("Error: invalid file name.")
        return

    regiao, data, hora = cabecalho

    estatisticas_texto = "\n".join(formatar_estatisticas(matriz))

    conteudo = (
        f"Report - {regiao} - {data} {hora}\n"
        f"Matrix:\n"
        f"{formatar_matriz(matriz)}\n"
        f"Symbol map (. L, : M, + H, * V, # X, ~ non-combustible):\n"
        f"{formatar_mapa_simbolos(matriz)}\n"
        f"Statistics:\n"
        f"{estatisticas_texto}\n"
    )

    try:
        with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
            ficheiro.write(conteudo)
        print(f"Report written to '{nome_ficheiro}'.")
    except OSError:
        print(f"Error: could not write to file '{nome_ficheiro}'.")