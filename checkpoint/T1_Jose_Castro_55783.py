# Tarefa 1: Load — José Castro (Nº 55783)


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


def main():
    cabecalho = None
    matriz = None

    while True:
        print("\n===== Checkpoint T1 (Load) =====")
        print("1 - Load file")
        print("0 - Exit")
        opcao = input("Option: ").strip()

        if opcao == "1":
            cabecalho, matriz = tarefa_load(cabecalho, matriz)
        elif opcao == "0":
            print("Exiting...")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
