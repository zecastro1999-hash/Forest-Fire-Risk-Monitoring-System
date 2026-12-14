def contar_nao_combustiveis_linha(matriz, r):
    # Número de células -1 na linha r
    conta = 0
    c = 0
    while c < len(matriz[r]):
        if matriz[r][c] == -1:
            conta += 1
        c += 1
    return conta


def contar_nao_combustiveis_coluna(matriz, c):
    # Número de células -1 na coluna c
    conta = 0
    r = 0
    while r < len(matriz):
        if matriz[r][c] == -1:
            conta += 1
        r += 1
    return conta


def encontrar_aceiros(matriz):
    # Devolve (linhas, colunas) com pelo menos 50% de células não combustíveis
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    linhas = []
    colunas = []

    r = 0
    while r < num_linhas:
        # conta/total >= 0.5  <=>  2*conta >= total (evita floats)
        if 2 * contar_nao_combustiveis_linha(matriz, r) >= num_colunas:
            linhas.append(r)
        r += 1

    c = 0
    while c < num_colunas:
        if 2 * contar_nao_combustiveis_coluna(matriz, c) >= num_linhas:
            colunas.append(c)
        c += 1

    return linhas, colunas


def tarefa_aceiros(cabecalho, matriz):
    # Tarefa 6 (Firebreak Candidates)
    if matriz is None or cabecalho is None:
        print("Aviso: Carregue primeiro um ficheiro através da opção 1.")
        return

    linhas, colunas = encontrar_aceiros(matriz)

    if len(linhas) == 0 and len(colunas) == 0:
        print("There are no natural firebreaks.")
        return

    print("Natural firebreak candidates:")
    i = 0
    while i < len(linhas):
        print(f"Row {linhas[i]}")
        i += 1
    i = 0
    while i < len(colunas):
        print(f"Column {colunas[i]}")
        i += 1