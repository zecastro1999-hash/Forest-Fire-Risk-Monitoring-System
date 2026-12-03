def ler_ficheiro(nome_ficheiro):

    # Lê e valida um ficheiro de dados.
    # Se estiver tudo válido, devolve (cabecalho, matriz).
    # Se houver qualquer erro, mostra a mensagem e devolve (None, None).

    # 1 Abrir o ficheiro em segurança
    try:
        with open(nome_ficheiro, "r", encoding="utf-8") as ficheiro:
            linhas_cruas = ficheiro.readlines()
    except FileNotFoundError:
        print(f"Erro: ficheiro ",{nome_ficheiro}," não foi encontrado.")
        return None, None
    except OSError:
        print(f"Erro: não foi possível ler o ficheiro ", {nome_ficheiro},".")
        return None, None

    # 2 Limpar espaços/'\n' das pontas e ignorar linhas vazias
    linhas = []
    i = 0
    while i < len(linhas_cruas):
        limpa = linhas_cruas[i].strip()
        if limpa != "":
            linhas.append(limpa)
        i += 1

    # Tem de existir pelo menos o cabeçalho e a linha das dimensões
    if len(linhas) < 2:
        print("Erro: ficheiro incompleto.")
        return None, None

    # 3 Ler e validar o cabeçalho: "Região; YYYY/MM/DD; HH:MM"
    partes_cabecalho = linhas[0].split(";")
    if len(partes_cabecalho) != 3:
        print("Erro: formato do cabeçalho inválido.")
        return None, None

    regiao = partes_cabecalho[0].strip()
    data = partes_cabecalho[1].strip()
    hora = partes_cabecalho[2].strip()

    if regiao == "" or data == "" or hora == "":
        print("Erro: os espaços no cabeçlho não podem estar vazios.")
        return None, None

    cabecalho = (regiao, data, hora)

    # 4 Ler e validar as dimensões: "linhas colunas"
    partes_dim = linhas[1].split()
    if len(partes_dim) != 2:
        print("Erro: dimensões de linhas erradas.")
        return None, None

    try:
        num_linhas = int(partes_dim[0])
        num_colunas = int(partes_dim[1])
    except ValueError:
        print("Erro: as dimensões têm de ser um número inteiro.")
        return None, None

    if num_linhas <= 0 or num_colunas <= 0:
        print("Erro: as dimensões têm de ser positivas.")
        return None, None

    # 5 Confirmar se o número de linhas de dados coincide com o cabeçalho
    linhas_matriz = linhas[2:]
    if len(linhas_matriz) != num_linhas:
        print(f"Erro: ficheiro com {len(linhas_matriz)} linhas em vez de {num_linhas}.")
        return None, None

    # 6 Construir e validar a matriz célula a célula
    matriz = []
    r = 0
    while r < num_linhas:
        tokens = linhas_matriz[r].split()

        if len(tokens) != num_colunas:
            print(f"Erro: linha {r} tem {len(tokens)} valores invés de {num_colunas}.")
            return None, None

        linha_atual = []
        c = 0
        while c < num_colunas:
            try:
                valor = int(tokens[c])
            except ValueError:
                print(f"Erro: numero inteiro inválido '{tokens[c]}' em linha {r}.")
                return None, None

            if valor < -1:
                print(f"Erro: valor inválido {valor} em fila {r} (o unico valor negativo possível é -1).")
                return None, None

            linha_atual.append(valor)
            c += 1

        matriz.append(linha_atual)
        r += 1

    return cabecalho, matriz


def tarefa_load(cabecalho_atual, matriz_atual):

    # Pede o nome do ficheiro ao utilizador e só substitui os dados
    # se a leitura for 100% bem-sucedida.
    nome_ficheiro = input("Nome do ficheiro: ").strip()
    novo_cabecalho, nova_matriz = ler_ficheiro(nome_ficheiro)

    if nova_matriz is None:
        return cabecalho_atual, matriz_atual

    regiao, data, hora = novo_cabecalho
    num_linhas = len(nova_matriz)
    num_colunas = len(nova_matriz[0])
    print(f"carregado '{regiao}' ({data} {hora}), {num_linhas} x {num_colunas} células.")
    return novo_cabecalho, nova_matriz


def main():
    cabecalho = None
    matriz = None

    while True:
        print("\n===== Forest Fire Risk Monitoring =====")
        print("1 - Carregar ficheiro")
        print("0 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cabecalho, matriz = tarefa_load(cabecalho, matriz)
        elif opcao == "0":
            break
        else:
            print("opção inválida.")


if __name__ == "__main__":
    main()