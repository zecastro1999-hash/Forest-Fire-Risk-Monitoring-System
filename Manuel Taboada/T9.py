import os
import sys

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_PASTA_JOSE = os.path.join(_BASE_DIR, "José_Castro")
if _PASTA_JOSE not in sys.path:
    sys.path.append(_PASTA_JOSE)

from T8 import (
    criar_matriz_arder,
    deslocamento_vento,
    mostrar_mapa_fogo,
    propagar_um_passo,
)


# Tarefa 9 - Full Simulation
def simular_incendio(matriz, r, c, vento):

    # Começar apenas com a célula de ignição a arder.
    a_arder = criar_matriz_arder(len(matriz), len(matriz[0]))
    a_arder[r][c] = True
    passos = 0

    # Repetir a propagação simultânea até não haver alterações.
    while True:
        novo_a_arder = propagar_um_passo(matriz, a_arder, vento)

        if novo_a_arder == a_arder:
            break

        a_arder = novo_a_arder
        passos += 1

    return a_arder, passos


def tarefa_full_simulation(matriz):

    # Verificar se existe uma matriz carregada.
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # Pedir e validar as coordenadas.
    try:
        r = int(input("Ignition row: ").strip())
        c = int(input("Ignition column: ").strip())
    except ValueError:
        print("Error: coordinates must be integers.")
        return

    # Verificar se as coordenadas estão dentro da matriz.
    if not (0 <= r < num_linhas and 0 <= c < num_colunas):
        print("Error: ignition cell is outside the grid.")
        return

    # Verificar se a célula é combustível.
    if matriz[r][c] == -1:
        print("Error: ignition cell must be combustible.")
        return

    # Pedir e validar a direção do vento.
    vento = input("Wind direction (N, S, E, W): ").strip().upper()

    if deslocamento_vento(vento) is None:
        print("Error: invalid wind direction (use N, S, E or W).")
        return

    # Executar a simulação completa.
    a_arder, passos = simular_incendio(matriz, r, c, vento)

    # Contar apenas células combustíveis e incluir a ignição.
    total = 0
    ardidas = 0

    for i in range(num_linhas):
        for j in range(num_colunas):
            if matriz[i][j] != -1:
                total += 1

                if a_arder[i][j]:
                    ardidas += 1

    # Calcular a percentagem de células ardidas.
    percentagem = ardidas * 100 / total

    # Apresentar os resultados.
    print(f"Steps that changed something: {passos}")
    print(f"Combustible cells burned: {percentagem:.2f}%")
    print("Final map:")

    mostrar_mapa_fogo(matriz, a_arder)
