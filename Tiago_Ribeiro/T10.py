import os
from Jose_Castro.T1 import ler_ficheiro


def obter_nivel_risco(valor):
    # Devolve a letra do nível de risco correspondente ao índice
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


def ordenar_registos_cronologicamente(registos):
    # Ordena a lista de (cabecalho, matriz) por (data, hora)
    # cabecalho = (regiao, data, hora)
    n = len(registos)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            data_hora_atual = (registos[j][0][1], registos[j][0][2])
            data_hora_seguinte = (registos[j + 1][0][1], registos[j + 1][0][2])
            if data_hora_atual > data_hora_seguinte:
                temp = registos[j]
                registos[j] = registos[j + 1]
                registos[j + 1] = temp
            j += 1
        i += 1
    return registos


def comparar_niveis_consecutivos(matriz_ant, matriz_atual):
    # Conta quantas células mudaram de nível de risco entre duas medições consecutivas
    num_linhas = len(matriz_ant)
    num_colunas = len(matriz_ant[0])
    alteracoes = 0

    r = 0
    while r < num_linhas:
        c = 0
        while c < num_colunas:
            nivel_ant = obter_nivel_risco(matriz_ant[r][c])
            nivel_atual = obter_nivel_risco(matriz_atual[r][c])
            if nivel_ant != nivel_atual:
                alteracoes += 1
            c += 1
        r += 1

    return alteracoes


def top_3_maiores_subidas(matriz_inicial, matriz_final):
    # Calcula a variação (final - inicial) das células combustíveis
    # e devolve as 3 células com maior subida
    num_linhas = len(matriz_inicial)
    num_colunas = len(matriz_inicial[0])
    variacoes = []

    r = 0
    while r < num_linhas:
        c = 0
        while c < num_colunas:
            v_ini = matriz_inicial[r][c]
            v_fim = matriz_final[r][c]
            # Apenas células combustíveis em ambos os registos
            if v_ini != -1 and v_fim != -1:
                diferenca = v_fim - v_ini
                variacoes.append((diferenca, r, c, v_ini, v_fim))
            c += 1
        r += 1

    # Ordenar por maior diferença decrescente (em caso de empate, menor linha e menor coluna)
    n = len(variacoes)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            atual = variacoes[j]
            seguinte = variacoes[j + 1]
            # Critério: maior diferença primeiro; desempate por linha (r) e coluna (c)
            trocar = False
            if atual[0] < seguinte[0]:
                trocar = True
            elif atual[0] == seguinte[0] and (atual[1], atual[2]) > (seguinte[1], seguinte[2]):
                trocar = True

            if trocar:
                variacoes[j] = seguinte
                variacoes[j + 1] = atual
            j += 1
        i += 1

    return variacoes[:3]


def tarefa_evolucao_multidia():
    # Tarefa 10 (Multi-day Evolution):
    # Lê todos os .txt de uma pasta, ordena cronologicamente e analisa a evolução.
    pasta = input("Caminho da pasta (ex: data/Evolucao_Valbom): ").strip()

    if not os.path.isdir(pasta):
        print(f"Erro: a pasta '{pasta}' não existe.")
        return

    ficheiros = os.listdir(pasta)
    registos = []
    dimensoes_esperadas = None

    i = 0
    while i < len(ficheiros):
        nome = ficheiros[i]
        if nome.lower().endswith(".txt"):
            caminho_completo = os.path.join(pasta, nome)
            cabecalho, matriz = ler_ficheiro(caminho_completo)

            if matriz is None:
                print(f"Aviso: ficheiro '{nome}' ignorado devido a erro de formato.")
            else:
                dims = (len(matriz), len(matriz[0]))
                if dimensoes_esperadas is None:
                    dimensoes_esperadas = dims
                    registos.append((cabecalho, matriz))
                elif dims != dimensoes_esperadas:
                    print(f"Erro: '{nome}' tem dimensões {dims}, diferentes de {dimensoes_esperadas}.")
                    return
                else:
                    registos.append((cabecalho, matriz))
        i += 1

    if len(registos) < 2:
        print("Erro: são necessários pelo menos 2 ficheiros .txt válidos na pasta.")
        return

    # Ordenar registos cronologicamente
    registos = ordenar_registos_cronologicamente(registos)

    print("\n=== Evolução Multidia ===")
    print(f"Ficheiros carregados por ordem cronológica ({len(registos)}):")
    k = 0
    while k < len(registos):
        regiao, data, hora = registos[k][0]
        print(f"  {k + 1}. {regiao} - {data} às {hora}")
        k += 1

    print("\n--- Alterações de Nível de Risco Consecutivas ---")
    k = 0
    while k < len(registos) - 1:
        cab_ant, mat_ant = registos[k]
        cab_seg, mat_seg = registos[k + 1]
        alteracoes = comparar_niveis_consecutivos(mat_ant, mat_seg)
        print(f"De {cab_ant[1]} {cab_ant[2]} para {cab_seg[1]} {cab_seg[2]}: {alteracoes} célula(s) mudaram de nível.")
        k += 1

    print("\n--- Top 3 Células com Maior Subida (Primeira -> Última Medição) ---")
    matriz_primeira = registos[0][1]
    matriz_ultima = registos[-1][1]
    top3 = top_3_maiores_subidas(matriz_primeira, matriz_ultima)

    if len(top3) == 0:
        print("Sem células combustíveis para comparar.")
    else:
        idx = 0
        while idx < len(top3):
            diff, r, c, v_ini, v_fim = top3[idx]
            sinal = "+" if diff > 0 else ""
            print(f"  {idx + 1}º lugar: Célula ({r}, {c}) -> {v_ini} para {v_fim} ({sinal}{diff})")
            idx += 1