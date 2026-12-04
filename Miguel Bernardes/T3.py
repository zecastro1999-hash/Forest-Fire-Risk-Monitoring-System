
def tarefa_mapa_risco(matriz):

    # Criar uma nova matriz para guardar as letras
    mapa = []

    # Percorrer todas as linhas da matriz original
    for linha in matriz:

        # Criar uma nova linha
        nova_linha = []

        # Percorrer todos os valores da linha
        for valor in linha:

            # Verificar o nível de risco
            if valor == -1:
                letra = "."

            elif valor <= 19:
                letra = "L"

            elif valor <= 39:
                letra = "M"

            elif valor <= 59:
                letra = "H"

            elif valor <= 79:
                letra = "V"

            else:
                letra = "X"

            # Adicionar a letra à nova linha
            nova_linha.append(letra)

        # Adicionar a linha completa ao mapa
        mapa.append(nova_linha)

    # Apresentar o mapa de risco
    print("\nMapa de Risco:")

    for linha in mapa:
        print(" ".join(linha))

    return mapa
