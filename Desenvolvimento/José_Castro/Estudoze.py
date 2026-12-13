import os


# ===== FUNÇÕES AUXILIARES =====

# devolve a letra do nível de risco correspondente ao valor
def nivel_risco(valor):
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


# faz uma cópia independente da matriz para não alterar a original
def copiar_matriz(matriz):
    copia = []
    for linha in matriz:
        copia.append(linha[:])
    return copia


# cria uma grelha booleana toda a False para marcar células a arder
def criar_matriz_arder(num_linhas, num_colunas):
    a_arder = []
    for _ in range(num_linhas):
        a_arder.append([False] * num_colunas)
    return a_arder


# formata a matriz em colunas alinhadas à direita ('--' para -1)
def formatar_matriz(matriz):
    largura = 2  # largura mínima por causa de '--'
    linhas_texto = []

    # converte os valores para texto e descobre a maior largura
    for linha in matriz:
        fila = []
        for valor in linha:
            texto = "--" if valor == -1 else str(valor)
            if len(texto) > largura:
                largura = len(texto)
            fila.append(texto)
        linhas_texto.append(fila)

    # alinha todas as células à direita com a mesma largura
    resultado = []
    for fila in linhas_texto:
        celulas_alinhadas = []
        for celula in fila:
            celulas_alinhadas.append(celula.rjust(largura))
        resultado.append(" ".join(celulas_alinhadas))
    return "\n".join(resultado)


# devolve o deslocamento (dr, dc) para onde o vento empurra o fogo
def deslocamento_vento(vento):
    if vento == "N":
        return 1, 0    # vento de Norte empurra para Sul
    if vento == "S":
        return -1, 0   # vento de Sul empurra para Norte
    if vento == "E":
        return 0, -1   # vento de Este empurra para Oeste
    if vento == "W":
        return 0, 1    # vento de Oeste empurra para Este
    return None


# imprime o mapa de risco com '*' nas células que estão a arder
def mostrar_mapa_fogo(matriz, a_arder):
    for r in range(len(matriz)):
        simbolos = []
        for c in range(len(matriz[0])):
            if a_arder[r][c]:
                simbolos.append("*")
            else:
                simbolos.append(nivel_risco(matriz[r][c]))
        print(" ".join(simbolos))


# ===== TAREFA 1: Load (José Castro) =====

# lê e valida um ficheiro de dados, devolvendo (cabecalho, matriz) ou (None, None)
def ler_ficheiro(nome_ficheiro):
    # tenta abrir e ler todas as linhas do ficheiro
    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
            linhas_cruas = ficheiro.readlines()
    except FileNotFoundError:
        print(f"Error: file '{nome_ficheiro}' not found. Nothing was loaded.")
        return None, None
    except OSError:
        print(f"Error: could not read file '{nome_ficheiro}'. Nothing was loaded.")
        return None, None

    # ignora linhas vazias ou só com espaços
    linhas = []
    for linha in linhas_cruas:
        limpa = linha.strip()
        if limpa != "":
            linhas.append(limpa)

    if len(linhas) < 2:
        print("Error: incomplete file. Nothing was loaded.")
        return None, None

    # lê e valida o cabeçalho (região; data; hora)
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

    # lê e valida as dimensões da matriz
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

    # valida o número de linhas e lê os valores da matriz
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

            # só -1 é permitido como valor negativo (não combustível)
            if valor < -1:
                print(f"Error: invalid value {valor} in row {r} (the only negative value allowed is -1). Nothing was loaded.")
                return None, None

            linha_atual.append(valor)
        matriz.append(linha_atual)

    return cabecalho, matriz


# pede o ficheiro ao utilizador e só substitui os dados se for válido
def tarefa_load(cabecalho_atual, matriz_atual):
    nome_ficheiro = input("File name: ").strip()
    novo_cabecalho, nova_matriz = ler_ficheiro(nome_ficheiro)

    # se falhar o carregamento, mantém os dados anteriores
    if nova_matriz is None:
        return cabecalho_atual, matriz_atual

    regiao, data, hora = novo_cabecalho
    num_linhas = len(nova_matriz)
    num_colunas = len(nova_matriz[0])
    print(f"Loaded '{regiao}' ({data} {hora}), {num_linhas} x {num_colunas} cells.")
    return novo_cabecalho, nova_matriz

# ===== TAREFA 8: Fire Spread - 1 step (José Castro) =====

# executa 1 passo simultâneo de propagação do fogo (também usada na Tarefa 9)
def propagar_um_passo(matriz, a_arder, vento):
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    # usa cópia para não misturar o estado atual com o próximo passo
    novo_a_arder = copiar_matriz(a_arder)

    vento_dr, vento_dc = deslocamento_vento(vento)
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # N, S, W, E

    # percorre todas as células a arder e testa os 4 vizinhos
    for r in range(num_linhas):
        for c in range(num_colunas):
            if a_arder[r][c]:
                for dr, dc in direcoes:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                        if not novo_a_arder[nr][nc]:
                            # H, V e X ardem sempre; M só arde se o vento empurrar nessa direção
                            nivel = nivel_risco(matriz[nr][nc])
                            if nivel in ("H", "V", "X"):
                                novo_a_arder[nr][nc] = True
                            elif nivel == "M" and dr == vento_dr and dc == vento_dc:
                                novo_a_arder[nr][nc] = True

    return novo_a_arder


# pede a célula de ignição e o vento e mostra 1 passo de propagação
def tarefa_fire_spread(matriz):
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # lê e valida as coordenadas de ignição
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

    # valida a direção do vento
    vento = input("Wind direction (N, S, E, W): ").strip().upper()
    if deslocamento_vento(vento) is None:
        print("Error: invalid wind direction (use N, S, E or W).")
        return

    # começa o fogo no ponto de ignição e avança 1 passo
    a_arder = criar_matriz_arder(num_linhas, num_colunas)
    a_arder[r][c] = True
    depois_passo = propagar_um_passo(matriz, a_arder, vento)

    print(f"State after 1 step (ignition ({r}, {c}), wind from {vento}):")
    mostrar_mapa_fogo(matriz, depois_passo)

# ===== TAREFA 13: Report File (José Castro) =====

# converte o valor da célula no símbolo especial pedido para o relatório
def simbolo_relatorio(valor):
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


# devolve o mapa de símbolos (. : + * # ~) formatado como texto
def formatar_mapa_simbolos(matriz):
    linhas_texto = []
    for linha in matriz:
        simbolos = []
        for valor in linha:
            simbolos.append(simbolo_relatorio(valor))
        linhas_texto.append(" ".join(simbolos))
    return "\n".join(linhas_texto)


# gera e grava o relatório completo num ficheiro indicado pelo utilizador
def tarefa_report_file(cabecalho, matriz):
    nome_ficheiro = input("Report file name: ").strip()
    if nome_ficheiro == "":
        print("Error: invalid file name.")
        return

    # monta o texto final com cabeçalho, matriz, mapa de símbolos e estatísticas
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

    # tenta criar/escrever o ficheiro de relatório
    try:
        with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
            ficheiro.write(conteudo)
        print(f"Report written to '{nome_ficheiro}'.")
    except OSError:
        print(f"Error: could not write to file '{nome_ficheiro}'.")

# ===== TAREFA 16: Firebreak Test (José Castro) =====

# devolve uma cópia da matriz com uma linha ('R') ou coluna ('C') posta a -1
def aplicar_aceiro(matriz, tipo, indice):
    copia = copiar_matriz(matriz)
    if tipo == "R":
        for c in range(len(copia[0])):
            copia[indice][c] = -1
    else:
        for r in range(len(copia)):
            copia[r][indice] = -1
    return copia


# verifica se a aldeia ardeu (células L ou -1 nunca ardem)
def aldeia_arde(matriz, a_arder_final, aldeia):
    vr, vc = aldeia
    nivel = nivel_risco(matriz[vr][vc])
    if nivel == "." or nivel == "L":
        return False
    return a_arder_final[vr][vc]


# compara a simulação completa sem aceiro e com o aceiro proposto
def tarefa_firebreak_test(matriz):
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # lê e valida o aceiro (formato 'R indice' ou 'C indice')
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

    # lê e valida a célula de ignição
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

    # lê e valida a posição da aldeia
    try:
        v_r = int(input("Village row: ").strip())
        v_c = int(input("Village column: ").strip())
    except ValueError:
        print("Error: village coordinates must be integers.")
        return

    if not (0 <= v_r < num_linhas and 0 <= v_c < num_colunas):
        print("Error: village cell is outside the grid.")
        return

    # o aceiro não pode passar por cima da ignição nem da aldeia
    if tipo == "R" and (indice == ig_r or indice == v_r):
        print("Error: firebreak cannot cover the ignition cell or the village.")
        return
    if tipo == "C" and (indice == ig_c or indice == v_c):
        print("Error: firebreak cannot cover the ignition cell or the village.")
        return

    # valida a direção do vento
    vento = input("Wind direction (N, S, E, W): ").strip().upper()
    if deslocamento_vento(vento) is None:
        print("Error: invalid wind direction (use N, S, E or W).")
        return

    ignicao = (ig_r, ig_c)
    aldeia = (v_r, v_c)

    # corre a simulação original e depois a simulação com o aceiro aplicado
    final_sem, _ = simular_incendio(matriz, ignicao[0], ignicao[1], vento)
    arde_sem = aldeia_arde(matriz, final_sem, aldeia)

    matriz_com_aceiro = aplicar_aceiro(matriz, tipo, indice)
    final_com, _ = simular_incendio(matriz_com_aceiro, ignicao[0], ignicao[1], vento)
    arde_com = aldeia_arde(matriz_com_aceiro, final_com, aldeia)

    # mostra os resultados e conclui se o aceiro protegeu a aldeia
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

# imprime as opções disponíveis no menu principal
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


# ciclo principal que mostra o menu e guarda os dados carregados
def main():
    cabecalho = None
    matriz = None

    while True:
        mostrar_menu()
        opcao = input("Option: ").strip()

        if opcao == "0":
            print("Exiting...")
            break
        # opção 1 carrega um ficheiro e opção 10 lê diretamente uma pasta
        elif opcao == "1":
            cabecalho, matriz = tarefa_load(cabecalho, matriz)
        elif opcao == "10":
            tarefa_evolucao_multidia()
        # as restantes tarefas precisam de uma matriz já carregada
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
