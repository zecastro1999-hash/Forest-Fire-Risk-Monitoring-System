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


def simbolo_relatorio(valor):
    #Converte o valor da célula no símbolo especial do relatório (Tarefa 13).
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
    return "~"  # Não combustível (-1)


def formatar_matriz(matriz):
    
    # Devolve a matriz como string, alinhada à direita em colunas iguais
    # com '--' nas células não combustíveis.
    # (Igual à lógica da Tarefa 2 do Bigmac!)
    
    largura = 2  # Mínimo 2 por causa do "--"
    r = 0
    while r < len(matriz):
        c = 0
        while c < len(matriz[r]):
            texto = "--" if matriz[r][c] == -1 else str(matriz[r][c])
            if len(texto) > largura:
                largura = len(texto)
            c += 1
        r += 1

    linhas_texto = []
    r = 0
    while r < len(matriz):
        colunas = []
        c = 0
        while c < len(matriz[r]):
            texto = "--" if matriz[r][c] == -1 else str(matriz[r][c])
            colunas.append(f"{texto:>{largura}}")
            c += 1
        linhas_texto.append(" ".join(colunas))
        r += 1

    return "\n".join(linhas_texto)


def formatar_mapa_simbolos(matriz):
    # Devolve o mapa de símbolos (. : + * # ~) como string.
    linhas_texto = []
    r = 0
    while r < len(matriz):
        simbolos = []
        c = 0
        while c < len(matriz[r]):
            simbolos.append(simbolo_relatorio(matriz[r][c]))
            c += 1
        linhas_texto.append(" ".join(simbolos))
        r += 1
    return "\n".join(linhas_texto)


def formatar_estatisticas(matriz):
    
    # Calcula e formata as estatísticas sobre células combustíveis.
    # (Igual à lógica da Tarefa 5 do Vitor!)
    
    cont_L = 0
    cont_M = 0
    cont_H = 0
    cont_V = 0
    cont_X = 0
    total_comb = 0
    soma_valores = 0
    max_valor = None
    max_pos = None

    r = 0
    while r < len(matriz):
        c = 0
        while c < len(matriz[r]):
            val = matriz[r][c]
            if val != -1:
                total_comb += 1
                soma_valores += val

                nivel = nivel_risco(val)
                if nivel == "L":
                    cont_L += 1
                elif nivel == "M":
                    cont_M += 1
                elif nivel == "H":
                    cont_H += 1
                elif nivel == "V":
                    cont_V += 1
                else:
                    cont_X += 1

                # Usar '>' estrito garante que em caso de empate fica a 1.ª ocorrência (row-major)
                if max_valor is None or val > max_valor:
                    max_valor = val
                    max_pos = (r, c)
            c += 1
        r += 1

    if total_comb == 0:
        return "No combustible cells in the matrix."

    media = soma_valores / total_comb
    linhas = [
        f"L (Low): {(cont_L / total_comb) * 100:.2f}%",
        f"M (Moderate): {(cont_M / total_comb) * 100:.2f}%",
        f"H (High): {(cont_H / total_comb) * 100:.2f}%",
        f"V (Very high): {(cont_V / total_comb) * 100:.2f}%",
        f"X (Maximum): {(cont_X / total_comb) * 100:.2f}%",
        f"Average of combustible cells: {media:.2f}",
        f"Maximum value: {max_valor} at {max_pos}",
    ]
    return "\n".join(linhas)


def tarefa_report_file(cabecalho, matriz):
    # Interface da Tarefa 13: pede o nome do ficheiro e grava o relatório completo.
    nome_ficheiro = input("Report file name: ").strip()
    if nome_ficheiro == "":
        print("Error: invalid file name.")
        return

    regiao, data, hora = cabecalho

    conteudo = (
        f"Report - {regiao} - {data} {hora}\n"
        f"Matrix:\n"
        f"{formatar_matriz(matriz)}\n"
        f"Symbol map (. L, : M, + H, * V, # X, ~ non-combustible):\n"
        f"{formatar_mapa_simbolos(matriz)}\n"
        f"Statistics:\n"
        f"{formatar_estatisticas(matriz)}\n"
    )

    try:
        with open(nome_ficheiro, "w", encoding="utf-8") as ficheiro:
            ficheiro.write(conteudo)
        print(f"Report written to '{nome_ficheiro}'.")
    except OSError:
        print(f"Error: could not write to file '{nome_ficheiro}'.")