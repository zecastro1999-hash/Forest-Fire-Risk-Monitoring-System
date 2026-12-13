def nivel_risco(valor):
    # Devolve a letra do nível de risco de um valor (-1 -> '.')
    if valor == -1:
        return "."
    if valor < 20:
        return "L"
    if valor < 40:
        return "M"
    if valor < 60:
        return "H"
    if valor < 80:
        return "V"
    return "X"


def calcular_estatisticas(matriz):
    # Considera apenas células combustíveis.
    # Devolve (contagens, total, media, maximo, pos_maximo) ou None se não houver células combustíveis.
    contagens = {"L": 0, "M": 0, "H": 0, "V": 0, "X": 0}
    total = 0
    soma = 0
    maximo = -1
    pos_maximo = None

    r = 0
    while r < len(matriz):
        c = 0
        while c < len(matriz[r]):
            valor = matriz[r][c]
            if valor != -1:
                contagens[nivel_risco(valor)] += 1
                total += 1
                soma += valor
                # '>' estrito: em empate fica a primeira ocorrência (row-major)
                if pos_maximo is None or valor > maximo:
                    maximo = valor
                    pos_maximo = (r, c)
            c += 1
        r += 1

    if total == 0:
        return None
    return contagens, total, soma / total, maximo, pos_maximo


def formatar_estatisticas(matriz):
    # Devolve as linhas de texto das estatísticas (reutilizável pela Tarefa 13)
    resultado = calcular_estatisticas(matriz)
    if resultado is None:
        return ["There are no combustible cells."]

    contagens, total, media, maximo, pos = resultado
    nomes = [("L", "Low"), ("M", "Moderate"), ("H", "High"),
             ("V", "Very high"), ("X", "Maximum")]

    linhas = []
    i = 0
    while i < len(nomes):
        letra, nome = nomes[i]
        percentagem = contagens[letra] * 100 / total
        linhas.append(f"{letra} ({nome}): {percentagem:.2f}%")
        i += 1
    linhas.append(f"Average of combustible cells: {media:.2f}")
    linhas.append(f"Maximum value: {maximo} at ({pos[0]}, {pos[1]})")
    return linhas


def tarefa_estatisticas(cabecalho, matriz):
    # Tarefa 5 (Statistics)
    if matriz is None or cabecalho is None:
        print("Aviso: Carregue primeiro um ficheiro através da opção 1.")
        return

    linhas = formatar_estatisticas(matriz)
    i = 0
    while i < len(linhas):
        print(linhas[i])
        i += 1
