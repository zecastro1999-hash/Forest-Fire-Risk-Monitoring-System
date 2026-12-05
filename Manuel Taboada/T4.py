from decimal import Decimal, InvalidOperation


# Função da Tarefa 2
def display_matrix(header: tuple[str, str, str], matrix: list[list[int]]) -> None:
    """
    Tarefa 2 (Display):
    Imprime o cabeçalho e a matriz alinhada à direita em colunas de largura
    uniforme, substituindo células não combustíveis (-1) por '--'.
    """
    if not matrix or not matrix[0]:
        print("Erro: Nenhuma matriz carregada.")
        return

    region, date_str, time_str = header
    print(f"\n=== Grelha de Risco: {region} ({date_str} às {time_str}) ===")

    # Converter valores para string ('--' para -1) e descobrir a largura máxima
    formatted_rows: list[list[str]] = []
    max_width = 2  # largura mínima de '--'

    for row in matrix:
        formatted_row = []
        for val in row:
            text = "--" if val == -1 else str(val)
            if len(text) > max_width:
                max_width = len(text)
            formatted_row.append(text)
        formatted_rows.append(formatted_row)

    # Imprimir cada linha com alinhamento à direita e largura uniforme
    for formatted_row in formatted_rows:
        line = " ".join(cell.rjust(max_width) for cell in formatted_row)
        print(line)
    print()


# Função da Tarefa 3
def tarefa_mapa_risco(matriz):

    # Criar uma nova matriz para guardar as letras
    mapa = []

    # Percorrer todas as linhas da matriz original
    for linha in matriz:

        # Criar uma nova linha
        nova_linha = []

        # Percorrer todos os valores da linha
        for valor in linha:

            # Verificar o nível de risco
            if valor == -1:
                letra = "."

            elif valor <= 19:
                letra = "L"

            elif valor <= 39:
                letra = "M"

            elif valor <= 59:
                letra = "H"

            elif valor <= 79:
                letra = "V"

            else:
                letra = "X"

            # Adicionar a letra à nova linha
            nova_linha.append(letra)

        # Adicionar a linha completa ao mapa
        mapa.append(nova_linha)

    # Apresentar o mapa de risco
    print("\nMapa de Risco:")

    for linha in mapa:
        print(" ".join(linha))

    return mapa


# Tarefa 4 - Weather Adjustment
def tarefa_ajuste_meteorologico(cabecalho, matriz):

    # Verificar se existem dados carregados
    if cabecalho is None or not matriz or not matriz[0]:
        print("Erro: Nenhuma matriz carregada.")
        return

    # Pedir a percentagem ao utilizador
    entrada = input("Percentagem de ajuste: ").strip().replace(",", ".")

    # Validar a percentagem introduzida
    try:
        percentagem = Decimal(entrada)

        if not percentagem.is_finite():
            raise InvalidOperation

        numerador, denominador = percentagem.as_integer_ratio()

    except (InvalidOperation, ValueError):
        print("Erro: Percentagem inválida.")
        return

    # Calcular o fator de ajuste
    divisor = 100 * denominador
    fator = divisor + numerador

    # Percorrer todas as linhas e colunas da matriz
    for r in range(len(matriz)):
        for c in range(len(matriz[r])):

            valor = matriz[r][c]

            # Ignorar células não combustíveis
            if valor != -1:

                # Calcular e arredondar o novo valor
                novo_valor = (2 * valor * fator + divisor) // (2 * divisor)

                # Impedir valores negativos
                if novo_valor < 0:
                    novo_valor = 0

                # Atualizar a matriz original
                matriz[r][c] = novo_valor

    # Apresentar mensagem de sucesso
    print(f"Ajuste de {percentagem}% aplicado.")

    # Apresentar a matriz atualizada (Tarefa 2)
    display_matrix(cabecalho, matriz)

    # Apresentar o mapa de risco atualizado (Tarefa 3)
    tarefa_mapa_risco(matriz)
