import os
import sys

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _pasta in ("Tiago_Ribeiro", "Miguel Bernardes"):
    _caminho = os.path.join(_BASE_DIR, _pasta)
    if _caminho not in sys.path:
        sys.path.append(_caminho)

from T2 import display_matrix
from T3 import tarefa_mapa_risco


# Tarefa 4 - Weather Adjustment
def tarefa_ajuste_meteorologico(cabecalho, matriz):

    # Verificar se existem dados carregados
    if cabecalho is None or not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    # Pedir a percentagem ao utilizador
    entrada = input("Adjustment percentage: ").strip().replace(",", ".")

    # Validar a percentagem introduzida
    try:
        percentagem = float(entrada)
    except ValueError:
        print("Error: invalid percentage.")
        return

    e_inteiro = (percentagem == int(percentagem))
    p_int = int(percentagem)

    # Percorrer todas as linhas e colunas da matriz
    for r in range(len(matriz)):
        for c in range(len(matriz[r])):
            valor = matriz[r][c]

            # Ignorar células não combustíveis
            if valor != -1:
                # Arredondamento half-up (0.5 arredonda para cima)
                if e_inteiro:
                    novo_valor = (valor * (100 + p_int) + 50) // 100
                else:
                    bruto = valor * (1.0 + percentagem / 100.0)
                    novo_valor = int(bruto + 0.5) if bruto >= 0 else 0

                # Impedir valores negativos
                if novo_valor < 0:
                    novo_valor = 0

                # Atualizar a matriz original
                matriz[r][c] = novo_valor

    # Apresentar mensagem de sucesso
    if e_inteiro:
        print(f"Adjustment of {p_int}% applied.")
    else:
        print(f"Adjustment of {percentagem}% applied.")

    # Apresentar a matriz atualizada (Tarefa 2) e mapa de risco (Tarefa 3)
    display_matrix(cabecalho, matriz)
    print("Risk map:")
    tarefa_mapa_risco(matriz)
