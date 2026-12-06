# Tarefa 12 - Fuel Clusters
def explorar_cluster(matriz, visitadas, r, c, minimo):

    # Guardar as células que ainda precisam de ser exploradas.
    pendentes = [(r, c)]
    visitadas[r][c] = True
    tamanho = 0

    # Direções possíveis: Norte, Sul, Oeste e Este.
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Explorar todas as células pertencentes ao grupo.
    while pendentes:
        linha, coluna = pendentes.pop()
        tamanho += 1

        for dr, dc in direcoes:
            nr = linha + dr
            nc = coluna + dc

            # Verificar se o vizinho está dentro da matriz.
            if 0 <= nr < len(matriz) and 0 <= nc < len(matriz[0]):

                # Verificar se ainda não foi visitado e se cumpre o nível mínimo.
                if not visitadas[nr][nc] and matriz[nr][nc] >= minimo:
                    visitadas[nr][nc] = True
                    pendentes.append((nr, nc))

    return tamanho


def tarefa_fuel_clusters(matriz):

    # Verificar se existe uma matriz carregada.
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    # Pedir o nível mínimo de risco.
    nivel = input("Threshold level (L, M, H, V, X): ").strip().upper()

    # Associar cada nível ao seu valor mínimo.
    limites = {"L": 0, "M": 20, "H": 40, "V": 60, "X": 80}

    # Validar o nível introduzido.
    if nivel not in limites:
        print("Error: invalid threshold level (use L, M, H, V or X).")
        return

    minimo = limites[nivel]
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # Criar uma matriz booleana para não contar células duas vezes.
    visitadas = []

    for r in range(num_linhas):
        linha = []

        for c in range(num_colunas):
            linha.append(False)

        visitadas.append(linha)

    # Guardar os tamanhos dos grupos e a informação do maior grupo.
    tamanhos = []
    maior = 0
    primeira_celula = None

    # Percorrer por linhas, da esquerda para a direita.
    for r in range(num_linhas):
        for c in range(num_colunas):

            # Verificar se a célula pertence a um grupo ainda não explorado.
            if not visitadas[r][c] and matriz[r][c] >= minimo:

                tamanho = explorar_cluster(matriz, visitadas, r, c, minimo)
                tamanhos.append(tamanho)

                # Em empate, manter o primeiro grupo encontrado.
                if tamanho > maior:
                    maior = tamanho
                    primeira_celula = (r, c)

    # Ordenar os tamanhos por ordem decrescente.
    tamanhos.sort(reverse=True)

    # Apresentar os resultados.
    print(f"Number of clusters: {len(tamanhos)}")
    print(f"Sizes: {tamanhos}")

    # Verificar se existe pelo menos um grupo.
    if primeira_celula is None:
        print("Largest cluster: none.")
    else:
        print(f"Largest cluster: {maior} cells, first cell {primeira_celula}")
