# Tarefa 3: Risk Map — Miguel Bernardes (Nº 56017)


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


def tarefa_mapa_risco(matriz):
    """Cria e imprime a matriz com as letras dos níveis de risco."""
    mapa = []
    for linha in matriz:
        nova_linha = []
        for valor in linha:
            nova_linha.append(nivel_risco(valor))
        mapa.append(nova_linha)

    for linha in mapa:
        print(" ".join(linha))

    return mapa


if __name__ == "__main__":
    exemplo_matriz = [
        [12, 18, 25, -1, 67, 88, 72, 80],
        [8, 14, 33, -1, 75, 90, 78, 75],
        [5, 11, 38, 22, 81, 85, 67, 68],
        [9, -1, -1, -1, -1, 28, -1, -1],
        [6, 13, 35, 58, 62, 77, 41, 19],
        [3, 7, 21, 44, 69, 83, 55, 26],
    ]
    print("Risk map:")
    tarefa_mapa_risco(exemplo_matriz)
