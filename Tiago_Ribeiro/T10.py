import os
import sys

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _pasta in ("José_Castro", "Vitor_Amorim"):
    _caminho = os.path.join(_BASE_DIR, _pasta)
    if _caminho not in sys.path:
        sys.path.append(_caminho)

from José_Castro.T1 import ler_ficheiro
from Vitor_Amorim.T5 import nivel_risco


def ordenar_registos_cronologicamente(registos):
    # Ordena a lista de (nome_ficheiro, cabecalho, matriz) por (data, hora)
    # cabecalho = (regiao, data, hora)
    n = len(registos)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            data_hora_atual = (registos[j][1][1], registos[j][1][2])
            data_hora_seguinte = (registos[j + 1][1][1], registos[j + 1][1][2])
            if data_hora_atual > data_hora_seguinte:
                temp = registos[j]
                registos[j] = registos[j + 1]
                registos[j + 1] = temp
            j += 1
        i += 1
    return registos


def comparar_niveis_consecutivos(matriz_ant, matriz_atual):
    # Calcula a percentagem de células cujo nível mudou entre duas medições consecutivas,
    # ignorando células não combustíveis (-1) em qualquer uma das duas medições.
    num_linhas = len(matriz_ant)
    num_colunas = len(matriz_ant[0])
    alteracoes = 0
    validas = 0

    r = 0
    while r < num_linhas:
        c = 0
        while c < num_colunas:
            v_ant = matriz_ant[r][c]
            v_atual = matriz_atual[r][c]
            if v_ant != -1 and v_atual != -1:
                validas += 1
                if nivel_risco(v_ant) != nivel_risco(v_atual):
                    alteracoes += 1
            c += 1
        r += 1

    if validas == 0:
        return 0.0
    return (alteracoes * 100.0) / validas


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
    # Tarefa 10 (Evolução Multidia):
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
                    registos.append((nome, cabecalho, matriz))
                elif dims != dimensoes_esperadas:
                    print(f"Erro: o ficheiro '{nome}' tem dimensões {dims[0]} x {dims[1]} em vez de {dimensoes_esperadas[0]} x {dimensoes_esperadas[1]}.")
                    return
                else:
                    registos.append((nome, cabecalho, matriz))
        i += 1

    if len(registos) < 2:
        print("Erro: são necessários pelo menos 2 ficheiros .txt válidos na pasta.")
        return

    # Ordenar registos cronologicamente
    registos = ordenar_registos_cronologicamente(registos)

    print("Medições por ordem cronológica:")
    k = 0
    while k < len(registos):
        nome_fich, cab, _ = registos[k]
        _, data, hora = cab
        print(f"{k + 1}. {data} {hora} ({nome_fich})")
        k += 1

    k = 0
    while k < len(registos) - 1:
        _, cab_ant, mat_ant = registos[k]
        _, cab_seg, mat_seg = registos[k + 1]
        pct = comparar_niveis_consecutivos(mat_ant, mat_seg)
        print(f"Alteração {cab_ant[1]} {cab_ant[2]} -> {cab_seg[1]} {cab_seg[2]}: {pct:.2f}% das células mudaram de nível")
        k += 1

    print("Top 3 maiores subidas da primeira para a última medição:")
    matriz_primeira = registos[0][2]
    matriz_ultima = registos[-1][2]
    top3 = top_3_maiores_subidas(matriz_primeira, matriz_ultima)

    if len(top3) == 0:
        print("Sem células combustíveis para comparar.")
    else:
        idx = 0
        while idx < len(top3):
            diff, r, c, v_ini, v_fim = top3[idx]
            sinal = "+" if diff > 0 else ""
            print(f"({r}, {c}): {sinal}{diff}")
            idx += 1