from Tiago_Ribeiro.T2 import display_matrix


def copiar_matriz(matriz):
    # Cria uma cópia independente da matriz (sem alterar a original)
    copia = []
    r = 0
    while r < len(matriz):
        linha_copia = []
        c = 0
        while c < len(matriz[r]):
            linha_copia.append(matriz[r][c])
            c += 1
        copia.append(linha_copia)
        r += 1
    return copia


def contar_vizinhos_risco_alto(matriz, r, c):
    # Conta quantos dos 8 vizinhos de (r, c) têm nível H, V ou X (índice >= 40)
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    contador = 0

    dr = -1
    while dr <= 1:
        dc = -1
        while dc <= 1:
            if dr != 0 or dc != 0:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                    if matriz[nr][nc] >= 40:  # 40-59 (H), 60-79 (V), >=80 (X)
                        contador += 1
            dc += 1
        dr += 1

    return contador


def encontrar_melhor_celula(matriz):
    # Procura a célula combustível (valor >= 0) com mais vizinhos H, V ou X.
    # Desempate: menor linha, depois menor coluna (ordem row-major).
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    melhor_pos = None
    max_vizinhos = -1

    r = 0
    while r < num_linhas:
        c = 0
        while c < num_colunas:
            if matriz[r][c] >= 0:
                vizinhos = contar_vizinhos_risco_alto(matriz, r, c)
                if vizinhos > max_vizinhos:
                    max_vizinhos = vizinhos
                    melhor_pos = (r, c)
            c += 1
        r += 1

    return melhor_pos, max_vizinhos


def tarefa_equipas_combate(cabecalho, matriz):
    # Tarefa 14 (Firefighting Teams):
    # Posiciona até N equipas numa cópia da matriz, criando aceiros (-1).
    if matriz is None or cabecalho is None:
        print("Aviso: Carregue primeiro um ficheiro através da opção 1.")
        return

    entrada = input("Número máximo de equipas de combate (N): ").strip()
    try:
        n_equipas = int(entrada)
    except ValueError:
        print("Erro: o número de equipas tem de ser um inteiro.")
        return

    if n_equipas <= 0:
        print("Erro: o número de equipas tem de ser positivo.")
        return

    matriz_copia = copiar_matriz(matriz)
    equipas_posicionadas = []

    equipa = 1
    while equipa <= n_equipas:
        melhor_pos, num_vizinhos = encontrar_melhor_celula(matriz_copia)

        # Para se não existirem mais células combustíveis disponíveis
        if melhor_pos is None:
            print("Aviso: não existem mais células combustíveis disponíveis.")
            break

        r, c = melhor_pos
        valor_anterior = matriz_copia[r][c]
        matriz_copia[r][c] = -1  # Cria faixa de contenção na cópia
        equipas_posicionadas.append((equipa, r, c, valor_anterior, num_vizinhos))
        equipa += 1

    print("\n=== Posicionamento de Equipas de Combate ===")
    if len(equipas_posicionadas) == 0:
        print("Nenhuma equipa foi posicionada.")
    else:
        i = 0
        while i < len(equipas_posicionadas):
            num_eq, r, c, val_ant, viz = equipas_posicionadas[i]
            print(f"  Equipa {num_eq}: célula ({r}, {c}) [índice anterior: {val_ant}, vizinhos H/V/X: {viz}] -> convertida em '--'")
            i += 1

        print("\nMatriz resultante com as faixas de contenção (cópia):")
        display_matrix(cabecalho, matriz_copia)