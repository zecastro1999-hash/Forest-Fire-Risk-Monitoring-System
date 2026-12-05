def nivel_risco(valor):
    # Devolve a letra de risco correspondente ao valor da célula.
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


def criar_matriz_arder(num_linhas, num_colunas):
    # Cria uma matriz num_linhas x num_colunas toda a False.
    a_arder = []
    r = 0
    while r < num_linhas:
        linha = []
        c = 0
        while c < num_colunas:
            linha.append(False)
            c += 1
        a_arder.append(linha)
        r += 1
    return a_arder


def copiar_matriz(matriz):
    # Faz uma cópia independente de uma matriz (para não alterar a original).
    copia = []
    r = 0
    while r < len(matriz):
        copia.append(matriz[r][:])
        r += 1
    return copia


def deslocamento_vento(vento):
    
    # Devolve (dr, dc) para a direção para ONDE o vento empurra o fogo.
    # Ex.: vento de Norte ('N') empurra para Sul (+1 na linha, 0 na coluna).
    
    if vento == "N":
        return 1, 0    # Empurra para Sul
    if vento == "S":
        return -1, 0   # Empurra para Norte
    if vento == "E":
        return 0, -1   # Empurra para Oeste
    if vento == "W":
        return 0, 1    # Empurra para Este
    return None


def propagar_um_passo(matriz, a_arder, vento):
    
    # Executa 1 passo SIMULTÂNEO de propagação do fogo.
    # Devolve uma nova matriz booleana com o estado atualizado.
    # (Esta é a função que o Manel vai reutilizar na Tarefa 9!)
    
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # Cópia do estado atual: lemos de 'a_arder' e escrevemos em 'novo_a_arder'
    novo_a_arder = copiar_matriz(a_arder)

    vento_dr, vento_dc = deslocamento_vento(vento)
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # N, S, W, E

    r = 0
    while r < num_linhas:
        c = 0
        while c < num_colunas:
            if a_arder[r][c]:
                d = 0
                while d < 4:
                    dr, dc = direcoes[d]
                    nr = r + dr
                    nc = c + dc

                    # Verificar se o vizinho está dentro da grelha
                    if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                        if not novo_a_arder[nr][nc]:
                            nivel = nivel_risco(matriz[nr][nc])
                            if nivel == "H" or nivel == "V" or nivel == "X":
                                novo_a_arder[nr][nc] = True
                            elif nivel == "M" and dr == vento_dr and dc == vento_dc:
                                novo_a_arder[nr][nc] = True
                    d += 1
            c += 1
        r += 1

    return novo_a_arder


def mostrar_mapa_fogo(matriz, a_arder):
    # Imprime o mapa de risco com '*' nas células que estão a arder.
    r = 0
    while r < len(matriz):
        simbolos = []
        c = 0
        while c < len(matriz[0]):
            if a_arder[r][c]:
                simbolos.append("*")
            else:
                simbolos.append(nivel_risco(matriz[r][c]))
            c += 1
        print(" ".join(simbolos))
        r += 1


def tarefa_fire_spread(matriz):
    # Interface da Tarefa 8: pede ignição e vento, valida e mostra 1 passo.
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    try:
        r = int(input("Ignition row: ").strip())
        c = int(input("Ignition column: ").strip())
    except ValueError:
        print("Error: coordinates must be integers.")
        return

    if not (0 <= r < num_linhas and 0 <= c < num_colunas):
        print("Error: ignition cell is outside the grid.")
        return

    if matriz[r][c] == -1:
        print("Error: ignition cell must be combustible.")
        return

    vento = input("Wind direction (N, S, E, W): ").strip().upper()
    if deslocamento_vento(vento) is None:
        print("Error: invalid wind direction (use N, S, E or W).")
        return

    a_arder = criar_matriz_arder(num_linhas, num_colunas)
    a_arder[r][c] = True

    depois_passo = propagar_um_passo(matriz, a_arder, vento)

    print(f"State after 1 step (ignition ({r}, {c}), wind from {vento}):")
    mostrar_mapa_fogo(matriz, depois_passo)