import os
import sys

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _pasta in ("José_Castro", "Tiago_Ribeiro", "Miguel Bernardes"):
    _caminho = os.path.join(_BASE_DIR, _pasta)
    if _caminho not in sys.path:
        sys.path.append(_caminho)

<<<<<<< HEAD:Tiago_Ribeiro/T14.py
from T2 import formatar_matriz
from Miguel_Bernardes.T3 import tarefa_mapa_risco
from José_Castro.T8 import copiar_matriz
=======
from Desenvolvimento.Tiago_Ribeiro.T2 import formatar_matriz
from T3 import tarefa_mapa_risco
from T8 import copiar_matriz
>>>>>>> 55110728523b8c80c80a148cbaf275d3e4036d3e:Desenvolvimento/Tiago_Ribeiro/T14.py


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


def aplicar_contencao(matriz, r, c):
    # Converte a célula (r, c) e todos os seus vizinhos (8 direções) de nível H, V ou X em -1.
    # Devolve o número total de células contidas.
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    matriz[r][c] = -1
    contidas = 1

    dr = -1
    while dr <= 1:
        dc = -1
        while dc <= 1:
            if dr != 0 or dc != 0:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < num_linhas and 0 <= nc < num_colunas:
                    if matriz[nr][nc] >= 40:
                        matriz[nr][nc] = -1
                        contidas += 1
            dc += 1
        dr += 1

    return contidas


def encontrar_melhor_celula(matriz):
    # Procura a célula combustível (valor >= 0) com mais vizinhos H, V ou X.
    # Desempate: menor linha, depois menor coluna (ordem row-major).
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    melhor_pos = None
    max_vizinhos = 0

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

    equipa = 1
    while equipa <= n_equipas:
        melhor_pos, num_vizinhos = encontrar_melhor_celula(matriz_copia)

        # Para se não existirem mais células com vizinhos H, V ou X
        if melhor_pos is None or num_vizinhos == 0:
            print("No more containment needed.")
            break

        r, c = melhor_pos
        contidas = aplicar_contencao(matriz_copia, r, c)
        print(f"Team {equipa} at ({r}, {c}): {contidas} cells contained")
        equipa += 1

    print("Final matrix:")
    print(formatar_matriz(matriz_copia))
    print("Risk map:")
    tarefa_mapa_risco(matriz_copia)