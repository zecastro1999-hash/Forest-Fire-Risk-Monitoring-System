def valores_combustiveis_ordenados(matriz):
    # Lista ordenada (sem repetições) dos valores das células combustíveis
    valores = []
    for linha in matriz:
        for v in linha:
            if v != -1 and v not in valores:
                valores.append(v)
    valores.sort()
    return valores


def explorar_ate_limiar(matriz, limiar):
    # BFS a partir de todas as células combustíveis da coluna 0 com valor <= limiar,
    # movendo-se em 4 direções apenas por células com valor entre 0 e limiar.
    # Devolve a matriz de 'pais' (None = não visitada, (-1, -1) = ponto de partida).
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    pais = []
    for r in range(num_linhas):
        pais.append([None] * num_colunas)

    fila = []
    for r in range(num_linhas):
        if matriz[r][0] != -1 and matriz[r][0] <= limiar:
            pais[r][0] = (-1, -1)
            fila.append((r, 0))

    direcoes = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    i = 0
    while i < len(fila):
        r, c = fila[i]
        i += 1
        for dr, dc in direcoes:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                if pais[nr][nc] is None and matriz[nr][nc] != -1 and matriz[nr][nc] <= limiar:
                    pais[nr][nc] = (r, c)
                    fila.append((nr, nc))
    return pais


def reconstruir_caminho(pais, destino):
    # Segue os pais do destino até ao ponto de partida e inverte
    caminho = []
    atual = destino
    while atual != (-1, -1):
        caminho.append(atual)
        atual = pais[atual[0]][atual[1]]
    caminho.reverse()
    return caminho


def travessia_mais_segura(matriz):
    # Devolve (perigo_minimo, caminho) ou None se não houver travessia.
    # Testa os limiares por ordem crescente: o primeiro que permite chegar
    # à coluna Este é o perigo mínimo (minimax).
    num_linhas = len(matriz)
    ultima_coluna = len(matriz[0]) - 1

    for limiar in valores_combustiveis_ordenados(matriz):
        pais = explorar_ate_limiar(matriz, limiar)
        # Entre as células Este alcançáveis, escolhe a de menor linha
        for r in range(num_linhas):
            if pais[r][ultima_coluna] is not None:
                return limiar, reconstruir_caminho(pais, (r, ultima_coluna))
    return None


def tarefa_travessia_segura(cabecalho, matriz):
    # Tarefa 15 (Safest Crossing Route)
    if matriz is None or cabecalho is None:
        print("Aviso: Carregue primeiro um ficheiro através da opção 1.")
        return

    resultado = travessia_mais_segura(matriz)
    if resultado is None:
        print("No crossing possible.")
        return

    perigo, caminho = resultado
    texto = []
    for (r, c) in caminho:
        texto.append(f"({r}, {c})")
    print(f"Minimum danger: {perigo}")
    print("Route: " + " -> ".join(texto))
