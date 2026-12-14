# Tarefa 4: Weather Adjustment — Manuel Taboada (Nº 55349)


def nivel_risco(valor):
    """Devolve a letra do nível de risco correspondente ao valor da célula."""
    if valor == -1:
        return "."
    if valor <= 19:
        return "L"
    if valor <= 39:
        return "M"
    if valor <= 59:
        return "H"
    if valor <= 79:
        return "V"
    return "X"


def display_matrix(matrix):
    """Imprime a matriz alinhada à direita em colunas de largura uniforme."""
    largura = 2
    linhas = []
    for row in matrix:
        fila = []
        for val in row:
            text = "--" if val == -1 else str(val)
            if len(text) > largura:
                largura = len(text)
            fila.append(text)
        linhas.append(fila)

    for fila in linhas:
        print(" ".join(c.rjust(largura) for c in fila))


def tarefa_mapa_risco(matriz):
    """Imprime o mapa de risco (L, M, H, V, X, .)."""
    for linha in matriz:
        print(" ".join(nivel_risco(v) for v in linha))


def aplicar_ajuste(matriz, percentagem):
    """Aplica o ajuste percentual às células combustíveis com arredondamento half-up."""
    e_inteiro = (percentagem == int(percentagem))
    p_int = int(percentagem)

    for r in range(len(matriz)):
        for c in range(len(matriz[r])):
            valor = matriz[r][c]
            if valor != -1:
                if e_inteiro:
                    novo_valor = (valor * (100 + p_int) + 50) // 100
                else:
                    bruto = valor * (1.0 + percentagem / 100.0)
                    novo_valor = int(bruto + 0.5) if bruto >= 0 else 0

                if novo_valor < 0:
                    novo_valor = 0
                matriz[r][c] = novo_valor


def tarefa_ajuste_meteorologico(cabecalho, matriz):
    """Pede a percentagem ao utilizador, atualiza a matriz e mostra matriz + mapa de risco."""
    if cabecalho is None or not matriz or not matriz[0]:
        print("Error: no matrix loaded.")
        return

    entrada = input("Adjustment percentage: ").strip().replace(",", ".")
    try:
        percentagem = float(entrada)
    except ValueError:
        print("Error: invalid percentage.")
        return

    aplicar_ajuste(matriz, percentagem)

    if percentagem == int(percentagem):
        print(f"Adjustment of {int(percentagem)}% applied.")
    else:
        print(f"Adjustment of {percentagem}% applied.")

    display_matrix(matriz)
    print("Risk map:")
    tarefa_mapa_risco(matriz)


if __name__ == "__main__":
    exemplo_matriz = [
        [12, 18, 25, -1, 67, 88, 72, 80],
        [8, 14, 33, -1, 75, 90, 78, 75],
        [5, 11, 38, 22, 81, 85, 67, 68],
        [9, -1, -1, -1, -1, 28, -1, -1],
        [6, 13, 35, 58, 62, 77, 41, 19],
        [3, 7, 21, 44, 69, 83, 55, 26],
    ]
    aplicar_ajuste(exemplo_matriz, 50)
    print("Adjustment of 50% applied.")
    display_matrix(exemplo_matriz)
    print("Risk map:")
    tarefa_mapa_risco(exemplo_matriz)
