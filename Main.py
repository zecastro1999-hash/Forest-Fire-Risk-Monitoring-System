import os


# ===== FUNÇÕES AUXILIARES =====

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


def copiar_matriz(matriz):
    """Cria uma cópia independente de uma matriz (sem alterar a original)."""
    copia = []
    for linha in matriz:
        copia.append(linha[:])
    return copia


def criar_matriz_arder(num_linhas, num_colunas):
    """Cria uma matriz booleana num_linhas x num_colunas inicializada a False."""
    a_arder = []
    for _ in range(num_linhas):
        a_arder.append([False] * num_colunas)
    return a_arder


def formatar_matriz(matriz):
    """Formata a matriz alinhada à direita em colunas de largura uniforme ('--' para -1)."""
    largura = 2  # largura mínima por causa de '--'
    linhas_texto = []

    for linha in matriz:
        fila = []
        for valor in linha:
            texto = "--" if valor == -1 else str(valor)
            if len(texto) > largura:
                largura = len(texto)
            fila.append(texto)
        linhas_texto.append(fila)

    resultado = []
    for fila in linhas_texto:
        celulas_alinhadas = []
        for celula in fila:
            celulas_alinhadas.append(celula.rjust(largura))
        resultado.append(" ".join(celulas_alinhadas))
    return "\n".join(resultado)


def deslocamento_vento(vento):
    """Devolve (dr, dc) para a direção para ONDE o vento empurra o fogo."""
    if vento == "N":
        return 1, 0    # Empurra para Sul
    if vento == "S":
        return -1, 0   # Empurra para Norte
    if vento == "E":
        return 0, -1   # Empurra para Oeste
    if vento == "W":
        return 0, 1    # Empurra para Este
    return None


def mostrar_mapa_fogo(matriz, a_arder):
    """Imprime o mapa de risco com '*' nas células que estão a arder."""
    for r in range(len(matriz)):
        simbolos = []
        for c in range(len(matriz[0])):
            if a_arder[r][c]:
                simbolos.append("*")
            else:
                simbolos.append(nivel_risco(matriz[r][c]))
        print(" ".join(simbolos))


# ===== TAREFA 1: Load (José Castro) =====

def ler_ficheiro(nome_ficheiro):
    """Lê e valida um ficheiro de dados. Devolve (cabecalho, matriz) ou (None, None)."""
    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
            linhas_cruas = ficheiro.readlines()
    except FileNotFoundError:
        print(f"Error: file '{nome_ficheiro}' not found. Nothing was loaded.")
        return None, None
    except OSError:
        print(f"Error: could not read file '{nome_ficheiro}'. Nothing was loaded.")
        return None, None

    linhas = []
    for linha in linhas_cruas:
        limpa = linha.strip()
        if limpa != "":
            linhas.append(limpa)

    if len(linhas) < 2:
        print("Error: incomplete file. Nothing was loaded.")
        return None, None

    partes_cabecalho = linhas[0].split(";")
    if len(partes_cabecalho) != 3:
        print("Error: invalid header format. Nothing was loaded.")
        return None, None

    regiao = partes_cabecalho[0].strip()
    data = partes_cabecalho[1].strip()
    hora = partes_cabecalho[2].strip()

    if regiao == "" or data == "" or hora == "":
        print("Error: header fields cannot be empty. Nothing was loaded.")
        return None, None

    cabecalho = (regiao, data, hora)

    partes_dim = linhas[1].split()
    if len(partes_dim) != 2:
        print("Error: invalid dimensions line. Nothing was loaded.")
        return None, None

    try:
        num_linhas = int(partes_dim[0])
        num_colunas = int(partes_dim[1])
    except ValueError:
        print("Error: dimensions must be integers. Nothing was loaded.")
        return None, None

    if num_linhas <= 0 or num_colunas <= 0:
        print("Error: dimensions must be positive. Nothing was loaded.")
        return None, None

    linhas_matriz = linhas[2:]
    if len(linhas_matriz) != num_linhas:
        print(f"Error: file has {len(linhas_matriz)} rows instead of {num_linhas}. Nothing was loaded.")
        return None, None

    matriz = []
    for r in range(num_linhas):
        tokens = linhas_matriz[r].split()
        if len(tokens) != num_colunas:
            print(f"Error: row {r} has {len(tokens)} values instead of {num_colunas}. Nothing was loaded.")
            return None, None

        linha_atual = []
        for c in range(num_colunas):
            try:
                valor = int(tokens[c])
            except ValueError:
                print(f"Error: invalid integer '{tokens[c]}' in row {r}. Nothing was loaded.")
                return None, None

            if valor < -1:
                print(f"Error: invalid value {valor} in row {r} (the only negative value allowed is -1). Nothing was loaded.")
                return None, None

            linha_atual.append(valor)
        matriz.append(linha_atual)

    return cabecalho, matriz


def tarefa_load(cabecalho_atual, matriz_atual):
    """Pede o nome do ficheiro ao utilizador e só substitui os dados se for válido."""
    nome_ficheiro = input("File name: ").strip()
    novo_cabecalho, nova_matriz = ler_ficheiro(nome_ficheiro)

    if nova_matriz is None:
        return cabecalho_atual, matriz_atual

    regiao, data, hora = novo_cabecalho
    num_linhas = len(nova_matriz)
    num_colunas = len(nova_matriz[0])
    print(f"Loaded '{regiao}' ({data} {hora}), {num_linhas} x {num_colunas} cells.")
    return novo_cabecalho, nova_matriz


# ===== TAREFA 2: Display (Tiago Ribeiro) =====

def display_matrix(matrix):
    """Imprime a matriz alinhada à direita em colunas de largura uniforme."""
    if not matrix or not matrix[0]:
        print("Error: no matrix loaded.")
        return
    print(formatar_matriz(matrix))


# ===== TAREFA 3: Risk Map (Miguel Bernardes) =====

def tarefa_mapa_risco(matriz):
    """Cria e imprime a matriz de níveis de risco (L, M, H, V, X, .)."""
    mapa = []
    for linha in matriz:
        nova_linha = []
        for valor in linha:
            nova_linha.append(nivel_risco(valor))
        mapa.append(nova_linha)

    for linha in mapa:
        print(" ".join(linha))

    return mapa


# ===== TAREFA 4: Weather Adjustment (Manuel Taboada) =====

def tarefa_ajuste_meteorologico(matriz):
    """Aplica um ajuste percentual p às células combustíveis com arredondamento half-up."""
    if not matriz or not matriz[0]:
        print("Error: no matrix loaded.")
        return

    entrada = input("Adjustment percentage: ").strip().replace(",", ".")
    try:
        percentagem = float(entrada)
    except ValueError:
        print("Error: invalid percentage.")
        return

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

    if e_inteiro:
        print(f"Adjustment of {p_int}% applied.")
    else:
        print(f"Adjustment of {percentagem}% applied.")

    display_matrix(matriz)
    print("Risk map:")
    tarefa_mapa_risco(matriz)


# ===== TAREFA 5: Statistics (Vitor Amorim) =====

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


def formatar_estatisticas(matriz):
    """Devolve as linhas de texto das estatísticas (reutilizada pela Tarefa 13)."""
    resultado = calcular_estatisticas(matriz)
    if resultado is None:
        return ["There are no combustible cells."]

    contagens, total, media, maximo, pos = resultado
    nomes = [
        ("L", "Low"),
        ("M", "Moderate"),
        ("H", "High"),
        ("V", "Very high"),
        ("X", "Maximum"),
    ]

    linhas = []
    for letra, nome in nomes:
        percentagem = contagens[letra] * 100 / total
        linhas.append(f"{letra} ({nome}): {percentagem:.2f}%")
    linhas.append(f"Average of combustible cells: {media:.2f}")
    linhas.append(f"Maximum value: {maximo} at ({pos[0]}, {pos[1]})")
    return linhas


def tarefa_estatisticas(matriz):
    """Imprime as estatísticas da matriz carregada."""
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    for linha in formatar_estatisticas(matriz):
        print(linha)


# ===== TAREFA 6: Firebreak Candidates (Vitor Amorim) =====

def contar_nao_combustiveis_linha(matriz, r):
    """Conta o número de células -1 na linha r."""
    conta = 0
    for valor in matriz[r]:
        if valor == -1:
            conta += 1
    return conta


def contar_nao_combustiveis_coluna(matriz, c):
    """Conta o número de células -1 na coluna c."""
    conta = 0
    for r in range(len(matriz)):
        if matriz[r][c] == -1:
            conta += 1
    return conta


def encontrar_aceiros(matriz):
    """Devolve (linhas, colunas) com pelo menos 50% de células não combustíveis."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    linhas = []
    colunas = []

    for r in range(num_linhas):
        if 2 * contar_nao_combustiveis_linha(matriz, r) >= num_colunas:
            linhas.append(r)

    for c in range(num_colunas):
        if 2 * contar_nao_combustiveis_coluna(matriz, c) >= num_linhas:
            colunas.append(c)

    return linhas, colunas


def tarefa_aceiros(matriz):
    """Lista linhas e colunas candidatas a aceiro natural."""
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    linhas, colunas = encontrar_aceiros(matriz)
    if len(linhas) == 0 and len(colunas) == 0:
        print("There are no natural firebreaks.")
        return

    print("Natural firebreak candidates:")
    for r in linhas:
        print(f"Row {r}")
    for c in colunas:
        print(f"Column {c}")


# ===== TAREFA 7: Watchtower Placement (Miguel Bernardes) =====

def tarefa_torre_vigia(matriz, K=None):
    """Encontra a janela K x K com maior média de células combustíveis."""
    numero_linhas = len(matriz)
    numero_colunas = len(matriz[0])
    limite = min(numero_linhas, numero_colunas)

    if K is None:
        entrada = input("Window size K: ").strip()
        try:
            K = int(entrada)
        except ValueError:
            print(f"Invalid K: it must be odd, at least 1 and at most {limite}.")
            return

    if K < 1 or K % 2 == 0 or K > numero_linhas or K > numero_colunas:
        print(f"Invalid K: it must be odd, at least 1 and at most {limite}.")
        return

    melhor_media = None
    melhor_linha = 0
    melhor_coluna = 0

    for linha in range(numero_linhas - K + 1):
        for coluna in range(numero_colunas - K + 1):
            soma = 0
            quantidade = 0

            for i in range(linha, linha + K):
                for j in range(coluna, coluna + K):
                    valor = matriz[i][j]
                    if valor != -1:
                        soma += valor
                        quantidade += 1

            if quantidade > 0:
                media_arredondada = round(soma / quantidade, 2)
                if melhor_media is None or media_arredondada > melhor_media:
                    melhor_media = media_arredondada
                    melhor_linha = linha
                    melhor_coluna = coluna

    if melhor_media is None:
        print("No suitable location.")
        return

    centro_linha = melhor_linha + K // 2
    centro_coluna = melhor_coluna + K // 2
    print(f"Watchtower at ({centro_linha}, {centro_coluna})")
    print(f"Average of the window: {melhor_media:.2f}")


# ===== TAREFA 8: Fire Spread - 1 step (José Castro) =====

def propagar_um_passo(matriz, a_arder, vento):
    """Executa 1 passo simultâneo de propagação do fogo (reutilizada pela Tarefa 9)."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    novo_a_arder = copiar_matriz(a_arder)

    vento_dr, vento_dc = deslocamento_vento(vento)
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # N, S, W, E

    for r in range(num_linhas):
        for c in range(num_colunas):
            if a_arder[r][c]:
                for dr, dc in direcoes:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                        if not novo_a_arder[nr][nc]:
                            nivel = nivel_risco(matriz[nr][nc])
                            if nivel in ("H", "V", "X"):
                                novo_a_arder[nr][nc] = True
                            elif nivel == "M" and dr == vento_dr and dc == vento_dc:
                                novo_a_arder[nr][nc] = True

    return novo_a_arder


def tarefa_fire_spread(matriz):
    """Pede célula de ignição e vento e mostra 1 passo de propagação."""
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


# ===== TAREFA 9: Full Simulation (Manuel Taboada) =====

def simular_incendio(matriz, r, c, vento):
    """Repete propagar_um_passo até estabilizar (reutilizada pela Tarefa 16)."""
    a_arder = criar_matriz_arder(len(matriz), len(matriz[0]))
    a_arder[r][c] = True
    passos = 0

    while True:
        novo_a_arder = propagar_um_passo(matriz, a_arder, vento)
        if novo_a_arder == a_arder:
            break
        a_arder = novo_a_arder
        passos += 1

    return a_arder, passos


def tarefa_full_simulation(matriz):
    """Executa a simulação completa até nada mudar."""
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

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

    a_arder, passos = simular_incendio(matriz, r, c, vento)

    total = 0
    ardidas = 0
    for i in range(num_linhas):
        for j in range(num_colunas):
            if matriz[i][j] != -1:
                total += 1
                if a_arder[i][j]:
                    ardidas += 1

    percentagem = ardidas * 100 / total
    print(f"Steps that changed something: {passos}")
    print(f"Combustible cells burned: {percentagem:.2f}%")
    print("Final map:")
    mostrar_mapa_fogo(matriz, a_arder)


# ===== TAREFA 10: Multi-day Evolution (Tiago Ribeiro) =====

def ordenar_registos_cronologicamente(registos):
    """Ordena a lista de (nome_ficheiro, cabecalho, matriz) por (data, hora)."""
    n = len(registos)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            data_hora_atual = (registos[j][1][1], registos[j][1][2])
            data_hora_seguinte = (registos[j + 1][1][1], registos[j + 1][1][2])
            if data_hora_atual > data_hora_seguinte:
                registos[j], registos[j + 1] = registos[j + 1], registos[j]
    return registos


def comparar_niveis_consecutivos(matriz_ant, matriz_atual):
    """Percentagem de células cujo nível mudou, ignorando -1 em qualquer medição."""
    num_linhas = len(matriz_ant)
    num_colunas = len(matriz_ant[0])
    alteracoes = 0
    validas = 0

    for r in range(num_linhas):
        for c in range(num_colunas):
            v_ant = matriz_ant[r][c]
            v_atual = matriz_atual[r][c]
            if v_ant != -1 and v_atual != -1:
                validas += 1
                if nivel_risco(v_ant) != nivel_risco(v_atual):
                    alteracoes += 1

    if validas == 0:
        return 0.0
    return (alteracoes * 100.0) / validas


def top_3_maiores_subidas(matriz_inicial, matriz_final):
    """Devolve as 3 células com maior subida entre a primeira e última medição."""
    num_linhas = len(matriz_inicial)
    num_colunas = len(matriz_inicial[0])
    variacoes = []

    for r in range(num_linhas):
        for c in range(num_colunas):
            v_ini = matriz_inicial[r][c]
            v_fim = matriz_final[r][c]
            if v_ini != -1 and v_fim != -1:
                diferenca = v_fim - v_ini
                variacoes.append((diferenca, r, c, v_ini, v_fim))

    n = len(variacoes)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            atual = variacoes[j]
            seguinte = variacoes[j + 1]
            if atual[0] < seguinte[0] or (
                atual[0] == seguinte[0] and (atual[1], atual[2]) > (seguinte[1], seguinte[2])
            ):
                variacoes[j], variacoes[j + 1] = seguinte, atual

    return variacoes[:3]


def tarefa_evolucao_multidia():
    """Carrega todos os .txt de uma pasta e analisa a evolução cronológica."""
    pasta = input("Folder path: ").strip()
    if not os.path.isdir(pasta):
        print(f"Error: folder '{pasta}' does not exist.")
        return

    ficheiros = os.listdir(pasta)
    registos = []
    dimensoes_esperadas = None

    for nome in ficheiros:
        if nome.lower().endswith(".txt"):
            caminho_completo = os.path.join(pasta, nome)
            cabecalho, matriz = ler_ficheiro(caminho_completo)

            if matriz is None:
                print(f"Warning: file '{nome}' skipped due to format error.")
            else:
                dims = (len(matriz), len(matriz[0]))
                if dimensoes_esperadas is None:
                    dimensoes_esperadas = dims
                    registos.append((nome, cabecalho, matriz))
                elif dims != dimensoes_esperadas:
                    print(
                        f"Error: file '{nome}' has dimensions {dims[0]} x {dims[1]} "
                        f"instead of {dimensoes_esperadas[0]} x {dimensoes_esperadas[1]}."
                    )
                    return
                else:
                    registos.append((nome, cabecalho, matriz))

    if len(registos) < 2:
        print("Error: at least 2 valid .txt files are required in the folder.")
        return

    registos = ordenar_registos_cronologicamente(registos)

    print("Measurements in chronological order:")
    for k in range(len(registos)):
        nome_fich, cab, _ = registos[k]
        _, data, hora = cab
        print(f"{k + 1}. {data} {hora} ({nome_fich})")

    for k in range(len(registos) - 1):
        _, cab_ant, mat_ant = registos[k]
        _, cab_seg, mat_seg = registos[k + 1]
        pct = comparar_niveis_consecutivos(mat_ant, mat_seg)
        print(f"Change {cab_ant[1]} {cab_ant[2]} -> {cab_seg[1]} {cab_seg[2]}: {pct:.2f}% of cells changed level")

    print("Top 3 rises from the first to the last measurement:")
    top3 = top_3_maiores_subidas(registos[0][2], registos[-1][2])
    if len(top3) == 0:
        print("No combustible cells to compare.")
    else:
        for diff, r, c, _, _ in top3:
            sinal = "+" if diff > 0 else ""
            print(f"({r}, {c}): {sinal}{diff}")


# ===== TAREFA 11: Shortest Evacuation Route (Miguel Bernardes) =====

def tarefa_rota_evacuacao(matriz, linha_vila=None, coluna_vila=None):
    """Encontra a rota mais curta (BFS) por células L/M até à fronteira."""
    numero_linhas = len(matriz)
    numero_colunas = len(matriz[0])

    if linha_vila is None or coluna_vila is None:
        try:
            linha_vila = int(input("Village row: ").strip())
            coluna_vila = int(input("Village column: ").strip())
        except ValueError:
            print("Error: coordinates must be integers.")
            return

    if not (0 <= linha_vila < numero_linhas and 0 <= coluna_vila < numero_colunas):
        print("No safe route")
        return

    valor = matriz[linha_vila][coluna_vila]
    if valor == -1 or valor >= 40:
        print("No safe route")
        return

    if (
        linha_vila == 0
        or linha_vila == numero_linhas - 1
        or coluna_vila == 0
        or coluna_vila == numero_colunas - 1
    ):
        print("Route:", (linha_vila, coluna_vila))
        print("Steps: 0")
        return

    fila = [(linha_vila, coluna_vila)]
    caminhos = {(linha_vila, coluna_vila): [(linha_vila, coluna_vila)]}
    direcoes = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    fronteiras_minimas = []
    distancia_minima = None

    while fila:
        linha, coluna = fila.pop(0)
        dist_atual = len(caminhos[(linha, coluna)]) - 1

        if distancia_minima is not None and dist_atual >= distancia_minima:
            break

        for dl, dc in direcoes:
            nl = linha + dl
            nc = coluna + dc
            if 0 <= nl < numero_linhas and 0 <= nc < numero_colunas:
                nova_pos = (nl, nc)
                if nova_pos not in caminhos:
                    novo_valor = matriz[nl][nc]
                    if 0 <= novo_valor <= 39:
                        novo_caminho = caminhos[(linha, coluna)] + [nova_pos]
                        caminhos[nova_pos] = novo_caminho

                        if (
                            nl == 0
                            or nl == numero_linhas - 1
                            or nc == 0
                            or nc == numero_colunas - 1
                        ):
                            distancia_minima = len(novo_caminho) - 1
                            fronteiras_minimas.append(nova_pos)
                        else:
                            fila.append(nova_pos)

    if fronteiras_minimas:
        melhor_destino = min(fronteiras_minimas)
        melhor_caminho = caminhos[melhor_destino]
        posicoes_texto = []
        for p in melhor_caminho:
            posicoes_texto.append(str(p))
        print("Route:", " -> ".join(posicoes_texto))
        print("Steps:", len(melhor_caminho) - 1)
        return

    print("No safe route")


# ===== TAREFA 12: Fuel Clusters (Manuel Taboada) =====

def explorar_cluster(matriz, visitadas, r, c, minimo):
    """Explora um componente conexo (4 direções) acima do limiar."""
    pendentes = [(r, c)]
    visitadas[r][c] = True
    tamanho = 0
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while pendentes:
        linha, coluna = pendentes.pop()
        tamanho += 1

        for dr, dc in direcoes:
            nr = linha + dr
            nc = coluna + dc
            if 0 <= nr < len(matriz) and 0 <= nc < len(matriz[0]):
                if not visitadas[nr][nc] and matriz[nr][nc] >= minimo:
                    visitadas[nr][nc] = True
                    pendentes.append((nr, nc))

    return tamanho


def tarefa_fuel_clusters(matriz):
    """Conta e ordena grupos de células combustíveis acima do limiar."""
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    nivel = input("Threshold level (L, M, H, V, X): ").strip().upper()
    limites = {"L": 0, "M": 20, "H": 40, "V": 60, "X": 80}

    if nivel not in limites:
        print("Error: invalid threshold level (use L, M, H, V or X).")
        return

    minimo = limites[nivel]
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    visitadas = []
    for _ in range(num_linhas):
        visitadas.append([False] * num_colunas)

    tamanhos = []
    maior = 0
    primeira_celula = None

    for r in range(num_linhas):
        for c in range(num_colunas):
            if not visitadas[r][c] and matriz[r][c] >= minimo:
                tamanho = explorar_cluster(matriz, visitadas, r, c, minimo)
                tamanhos.append(tamanho)
                if tamanho > maior:
                    maior = tamanho
                    primeira_celula = (r, c)

    tamanhos.sort(reverse=True)
    print(f"Number of clusters: {len(tamanhos)}")
    print(f"Sizes: {tamanhos}")

    if primeira_celula is None:
        print("Largest cluster: none.")
    else:
        print(f"Largest cluster: {maior} cells, first cell {primeira_celula}")


# ===== TAREFA 13: Report File (José Castro) =====

def simbolo_relatorio(valor):
    """Converte o valor da célula no símbolo especial do relatório (. : + * # ~)."""
    nivel = nivel_risco(valor)
    if nivel == "L":
        return "."
    if nivel == "M":
        return ":"
    if nivel == "H":
        return "+"
    if nivel == "V":
        return "*"
    if nivel == "X":
        return "#"
    return "~"


def formatar_mapa_simbolos(matriz):
    """Devolve o mapa de símbolos (. : + * # ~) como string."""
    linhas_texto = []
    for linha in matriz:
        simbolos = []
        for valor in linha:
            simbolos.append(simbolo_relatorio(valor))
        linhas_texto.append(" ".join(simbolos))
    return "\n".join(linhas_texto)


def tarefa_report_file(cabecalho, matriz):
    """Escreve o relatório completo num ficheiro fornecido pelo utilizador."""
    nome_ficheiro = input("Report file name: ").strip()
    if nome_ficheiro == "":
        print("Error: invalid file name.")
        return

    regiao, data, hora = cabecalho
    estatisticas_texto = "\n".join(formatar_estatisticas(matriz))

    conteudo = (
        f"Report - {regiao} - {data} {hora}\n"
        f"Matrix:\n"
        f"{formatar_matriz(matriz)}\n"
        f"Symbol map (. L, : M, + H, * V, # X, ~ non-combustible):\n"
        f"{formatar_mapa_simbolos(matriz)}\n"
        f"Statistics:\n"
        f"{estatisticas_texto}\n"
    )

    try:
        with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
            ficheiro.write(conteudo)
        print(f"Report written to '{nome_ficheiro}'.")
    except OSError:
        print(f"Error: could not write to file '{nome_ficheiro}'.")


# ===== TAREFA 14: Firefighting Teams (Tiago Ribeiro) =====

def contar_vizinhos_risco_alto(matriz, r, c):
    """Conta quantos dos 8 vizinhos de (r, c) têm nível H, V ou X (>= 40)."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    contador = 0

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr != 0 or dc != 0:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                    if matriz[nr][nc] >= 40:
                        contador += 1
    return contador


def aplicar_contencao(matriz, r, c):
    """Converte (r, c) e os seus vizinhos H, V ou X (8 direções) em -1."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    matriz[r][c] = -1
    contidas = 1

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr != 0 or dc != 0:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                    if matriz[nr][nc] >= 40:
                        matriz[nr][nc] = -1
                        contidas += 1
    return contidas


def encontrar_melhor_celula(matriz):
    """Escolhe a célula combustível com mais vizinhos H/V/X (desempate row-major)."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    melhor_pos = None
    max_vizinhos = 0

    for r in range(num_linhas):
        for c in range(num_colunas):
            if matriz[r][c] >= 0:
                vizinhos = contar_vizinhos_risco_alto(matriz, r, c)
                if vizinhos > max_vizinhos:
                    max_vizinhos = vizinhos
                    melhor_pos = (r, c)

    return melhor_pos, max_vizinhos


def tarefa_equipas_combate(matriz):
    """Posiciona até N equipas numa cópia da matriz, criando aceiros (-1)."""
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    entrada = input("Number of firefighting teams (N): ").strip()
    try:
        n_equipas = int(entrada)
    except ValueError:
        print("Error: number of teams must be an integer.")
        return

    if n_equipas <= 0:
        print("Error: number of teams must be positive.")
        return

    matriz_copia = copiar_matriz(matriz)

    for equipa in range(1, n_equipas + 1):
        melhor_pos, num_vizinhos = encontrar_melhor_celula(matriz_copia)
        if melhor_pos is None or num_vizinhos == 0:
            print("No more containment needed.")
            break

        r, c = melhor_pos
        contidas = aplicar_contencao(matriz_copia, r, c)
        print(f"Team {equipa} at ({r}, {c}): {contidas} cells contained")

    print("Final matrix:")
    print(formatar_matriz(matriz_copia))
    print("Risk map:")
    tarefa_mapa_risco(matriz_copia)


# ===== TAREFA 15: Safest Crossing Route (Vitor Amorim) =====

def valores_combustiveis_ordenados(matriz):
    """Devolve lista ordenada (sem repetições) dos valores combustíveis."""
    valores = []
    for linha in matriz:
        for v in linha:
            if v != -1 and v not in valores:
                valores.append(v)
    valores.sort()
    return valores


def explorar_ate_limiar(matriz, limiar):
    """BFS da coluna 0 até às células alcançáveis com valor <= limiar."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    pais = []
    for _ in range(num_linhas):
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
    """Reconstrói a rota do destino até à coluna 0."""
    caminho = []
    atual = destino
    while atual != (-1, -1):
        caminho.append(atual)
        atual = pais[atual[0]][atual[1]]
    caminho.reverse()
    return caminho


def travessia_mais_segura(matriz):
    """Determina a travessia Oeste -> Este de menor perigo máximo."""
    num_linhas = len(matriz)
    ultima_coluna = len(matriz[0]) - 1

    for limiar in valores_combustiveis_ordenados(matriz):
        pais = explorar_ate_limiar(matriz, limiar)
        for r in range(num_linhas):
            if pais[r][ultima_coluna] is not None:
                return limiar, reconstruir_caminho(pais, (r, ultima_coluna))
    return None


def tarefa_travessia_segura(matriz):
    """Imprime a rota de travessia mais segura Oeste -> Este."""
    if not matriz or not matriz[0]:
        print("Error: no file loaded.")
        return

    resultado = travessia_mais_segura(matriz)
    if resultado is None:
        print("No crossing possible.")
        return

    perigo, caminho = resultado
    posicoes_texto = []
    for r, c in caminho:
        posicoes_texto.append(f"({r}, {c})")
    print(f"Minimum danger: {perigo}")
    print("Route: " + " -> ".join(posicoes_texto))


# ===== TAREFA 16: Firebreak Test (José Castro) =====

def aplicar_aceiro(matriz, tipo, indice):
    """Devolve uma cópia da matriz com a linha ('R') ou coluna ('C') convertida para -1."""
    copia = copiar_matriz(matriz)
    if tipo == "R":
        for c in range(len(copia[0])):
            copia[indice][c] = -1
    else:
        for r in range(len(copia)):
            copia[r][indice] = -1
    return copia


def aldeia_arde(matriz, a_arder_final, aldeia):
    """Verifica se a aldeia ardeu (células L ou -1 nunca ardem)."""
    vr, vc = aldeia
    nivel = nivel_risco(matriz[vr][vc])
    if nivel == "." or nivel == "L":
        return False
    return a_arder_final[vr][vc]


def tarefa_firebreak_test(matriz):
    """Compara a simulação completa com e sem aceiro artificial."""
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    partes = input("Firebreak (e.g. R 3 or C 2): ").strip().upper().split()
    if len(partes) != 2 or partes[0] not in ("R", "C"):
        print("Error: invalid firebreak format (use 'R index' or 'C index').")
        return

    tipo = partes[0]
    try:
        indice = int(partes[1])
    except ValueError:
        print("Error: firebreak index must be an integer.")
        return

    if tipo == "R" and not (0 <= indice < num_linhas):
        print("Error: firebreak row is outside the grid.")
        return
    if tipo == "C" and not (0 <= indice < num_colunas):
        print("Error: firebreak column is outside the grid.")
        return

    try:
        ig_r = int(input("Ignition row: ").strip())
        ig_c = int(input("Ignition column: ").strip())
    except ValueError:
        print("Error: ignition coordinates must be integers.")
        return

    if not (0 <= ig_r < num_linhas and 0 <= ig_c < num_colunas):
        print("Error: ignition cell is outside the grid.")
        return
    if matriz[ig_r][ig_c] == -1:
        print("Error: ignition cell must be combustible.")
        return

    try:
        v_r = int(input("Village row: ").strip())
        v_c = int(input("Village column: ").strip())
    except ValueError:
        print("Error: village coordinates must be integers.")
        return

    if not (0 <= v_r < num_linhas and 0 <= v_c < num_colunas):
        print("Error: village cell is outside the grid.")
        return

    if tipo == "R" and (indice == ig_r or indice == v_r):
        print("Error: firebreak cannot cover the ignition cell or the village.")
        return
    if tipo == "C" and (indice == ig_c or indice == v_c):
        print("Error: firebreak cannot cover the ignition cell or the village.")
        return

    vento = input("Wind direction (N, S, E, W): ").strip().upper()
    if deslocamento_vento(vento) is None:
        print("Error: invalid wind direction (use N, S, E or W).")
        return

    ignicao = (ig_r, ig_c)
    aldeia = (v_r, v_c)

    final_sem, _ = simular_incendio(matriz, ignicao[0], ignicao[1], vento)
    arde_sem = aldeia_arde(matriz, final_sem, aldeia)

    matriz_com_aceiro = aplicar_aceiro(matriz, tipo, indice)
    final_com, _ = simular_incendio(matriz_com_aceiro, ignicao[0], ignicao[1], vento)
    arde_com = aldeia_arde(matriz_com_aceiro, final_com, aldeia)

    if arde_sem:
        print("Without firebreak: the village burns.")
    else:
        print("Without firebreak: the village does not burn.")

    if arde_com:
        print("With firebreak: the village burns.")
    else:
        print("With firebreak: the village does not burn.")

    if not arde_sem:
        print("Village was not at risk")
    elif not arde_com:
        print("Firebreak protects the village")
    else:
        print("Firebreak does not protect the village")


# ===== MENU PRINCIPAL =====

def mostrar_menu():
    print("\n===== Forest Fire Risk Monitoring =====")
    print("1  - Load file")
    print("2  - Display matrix")
    print("3  - Risk map")
    print("4  - Weather adjustment")
    print("5  - Statistics")
    print("6  - Firebreak candidates")
    print("7  - Watchtower placement")
    print("8  - Fire spread (1 step)")
    print("9  - Full simulation")
    print("10 - Multi-day evolution")
    print("11 - Shortest evacuation route")
    print("12 - Fuel clusters")
    print("13 - Report file")
    print("14 - Firefighting teams")
    print("15 - Safest crossing route")
    print("16 - Firebreak test")
    print("0  - Exit")


def main():
    cabecalho = None
    matriz = None

    while True:
        mostrar_menu()
        opcao = input("Option: ").strip()

        if opcao == "0":
            print("Exiting...")
            break
        elif opcao == "1":
            cabecalho, matriz = tarefa_load(cabecalho, matriz)
        elif opcao == "10":
            tarefa_evolucao_multidia()
        elif opcao in ("2", "3", "4", "5", "6", "7", "8", "9", "11", "12", "13", "14", "15", "16"):
            if cabecalho is None or matriz is None:
                print("Error: no file loaded. Please load a file first (option 1).")
            elif opcao == "2":
                display_matrix(matriz)
            elif opcao == "3":
                tarefa_mapa_risco(matriz)
            elif opcao == "4":
                tarefa_ajuste_meteorologico(matriz)
            elif opcao == "5":
                tarefa_estatisticas(matriz)
            elif opcao == "6":
                tarefa_aceiros(matriz)
            elif opcao == "7":
                tarefa_torre_vigia(matriz)
            elif opcao == "8":
                tarefa_fire_spread(matriz)
            elif opcao == "9":
                tarefa_full_simulation(matriz)
            elif opcao == "11":
                tarefa_rota_evacuacao(matriz)
            elif opcao == "12":
                tarefa_fuel_clusters(matriz)
            elif opcao == "13":
                tarefa_report_file(cabecalho, matriz)
            elif opcao == "14":
                tarefa_equipas_combate(matriz)
            elif opcao == "15":
                tarefa_travessia_segura(matriz)
            elif opcao == "16":
                tarefa_firebreak_test(matriz)
        else:
            print("Invalid option. Please choose between 0 and 16.")


if __name__ == "__main__":
    main()
