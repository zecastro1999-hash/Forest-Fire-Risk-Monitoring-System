import os
import sys

_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _pasta in ("José_Castro", "Manuel Taboada"):
    _caminho = os.path.join(_BASE_DIR, _pasta)
    if _caminho not in sys.path:
        sys.path.append(_caminho)

from Desenvolvimento.José_Castro.T8 import nivel_risco, copiar_matriz, deslocamento_vento
from T9 import simular_incendio


def aplicar_aceiro(matriz, tipo, indice):
    
    # Devolve uma CÓPIA da matriz com a linha ('R') ou coluna ('C')
    # convertida para não combustível (-1). Não altera a matriz original.
    
    copia = copiar_matriz(matriz)
    num_linhas = len(copia)
    num_colunas = len(copia[0])

    if tipo == "R":
        c = 0
        while c < num_colunas:
            copia[indice][c] = -1
            c += 1
    else:  # tipo == "C"
        r = 0
        while r < num_linhas:
            copia[r][indice] = -1
            r += 1

    return copia


def aldeia_arde(matriz, a_arder_final, aldeia):
    
    # Verifica se a aldeia ardeu.
    # Uma aldeia de nível L ou não combustível (-1) nunca arde.
    
    vr, vc = aldeia
    nivel = nivel_risco(matriz[vr][vc])
    if nivel == "." or nivel == "L":
        return False
    return a_arder_final[vr][vc]


def tarefa_firebreak_test(matriz):
    # Interface da Tarefa 16: valida os inputs, corre as 2 simulações e dá o veredito.
    num_linhas = len(matriz)
    num_colunas = len(matriz[0])

    # 1. Ler e validar o aceiro (ex.: "R 3" ou "C 2")
    partes = input("Firebreak (e.g. R 3 or C 2): ").strip().upper().split()
    if len(partes) != 2 or (partes[0] != "R" and partes[0] != "C"):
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

    # 2. Ler e validar a célula de ignição (tem de estar dentro e ser combustível)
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

    # 3. Ler e validar a aldeia (basta estar dentro da grelha; pode ser L ou -1!)
    try:
        v_r = int(input("Village row: ").strip())
        v_c = int(input("Village column: ").strip())
    except ValueError:
        print("Error: village coordinates must be integers.")
        return

    if not (0 <= v_r < num_linhas and 0 <= v_c < num_colunas):
        print("Error: village cell is outside the grid.")
        return

    # 4. O aceiro não pode passar em cima da ignição nem da aldeia
    if tipo == "R" and (indice == ig_r or indice == v_r):
        print("Error: firebreak cannot cover the ignition cell or the village.")
        return
    if tipo == "C" and (indice == ig_c or indice == v_c):
        print("Error: firebreak cannot cover the ignition cell or the village.")
        return

    # 5. Ler e validar o vento
    vento = input("Wind direction (N, S, E, W): ").strip().upper()
    if deslocamento_vento(vento) is None:
        print("Error: invalid wind direction (use N, S, E or W).")
        return

    ignicao = (ig_r, ig_c)
    aldeia = (v_r, v_c)

    # 6. Simulação 1: matriz original (sem aceiro)
    final_sem, _ = simular_incendio(matriz, ig_r, ig_c, vento)
    arde_sem = aldeia_arde(matriz, final_sem, aldeia)

    # 7. Simulação 2: cópia com o aceiro aplicado
    matriz_com_aceiro = aplicar_aceiro(matriz, tipo, indice)
    final_com, _ = simular_incendio(matriz_com_aceiro, ig_r, ig_c, vento)
    arde_com = aldeia_arde(matriz_com_aceiro, final_com, aldeia)

    # 8. Imprimir resultados exatamente no formato pedido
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