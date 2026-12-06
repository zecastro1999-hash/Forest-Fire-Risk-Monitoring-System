# Tarefa 5: Statistics — Vitor Amorim (Nº 55612)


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


def calcular_estatisticas(matriz):
    """Calcula estatísticas apenas sobre células combustíveis."""
    contagens = {"L": 0, "M": 0, "H": 0, "V": 0, "X": 0}
    total = 0
    soma = 0
    maximo = -1
    pos_maximo = None

    for r in range(len(matriz)):
        for c in range(len(matriz[r])):
            valor = matriz[r][c]
            if valor != -1:
                contagens[nivel_risco(valor)] += 1
                total += 1
                soma += valor
                if pos_maximo is None or valor > maximo:
                    maximo = valor
                    pos_maximo = (r, c)

    if total == 0:
        return None
    return contagens, total, soma / total, maximo, pos_maximo


def tarefa_estatisticas(cabecalho, matriz):
    """Imprime as estatísticas das células combustíveis."""
    if matriz is None or cabecalho is None:
        print("Error: no file loaded.")
        return

    resultado = calcular_estatisticas(matriz)
    if resultado is None:
        print("There are no combustible cells.")
        return

    contagens, total, media, maximo, pos = resultado
    nomes = [
        ("L", "Low"),
        ("M", "Moderate"),
        ("H", "High"),
        ("V", "Very high"),
        ("X", "Maximum"),
    ]

    for letra, nome in nomes:
        percentagem = contagens[letra] * 100 / total
        print(f"{letra} ({nome}): {percentagem:.2f}%")
    print(f"Average of combustible cells: {media:.2f}")
    print(f"Maximum value: {maximo} at ({pos[0]}, {pos[1]})")


if __name__ == "__main__":
    exemplo_cabecalho = ("Valbom", "2026/07/14", "15:30")
    exemplo_matriz = [
        [12, 18, 25, -1, 67, 88, 72, 80],
        [8, 14, 33, -1, 75, 90, 78, 75],
        [5, 11, 38, 22, 81, 85, 67, 68],
        [9, -1, -1, -1, -1, 28, -1, -1],
        [6, 13, 35, 58, 62, 77, 41, 19],
        [3, 7, 21, 44, 69, 83, 55, 26],
    ]
    tarefa_estatisticas(exemplo_cabecalho, exemplo_matriz)
