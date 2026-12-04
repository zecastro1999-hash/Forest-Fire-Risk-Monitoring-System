
def tarefa_rota_evacuacao(matriz, linha_vila, coluna_vila):

    # Verificar as dimensoes da matriz
    numero_linhas = len(matriz)
    numero_colunas = len(matriz[0])

    # Verificar se a posicao da aldeia e valida
    if linha_vila < 0 or linha_vila >= numero_linhas:
        print("No safe route")
        return

    if coluna_vila < 0 or coluna_vila >= numero_colunas:
        print("No safe route")
        return

    # A aldeia tem de estar numa celula L ou M
    valor = matriz[linha_vila][coluna_vila]

    if valor == -1 or valor >= 40:
        print("No safe route")
        return

    # Se a aldeia ja estiver na fronteira
    if (linha_vila == 0 or
        linha_vila == numero_linhas - 1 or
        coluna_vila == 0 or
        coluna_vila == numero_colunas - 1):

        print("Route:", (linha_vila, coluna_vila))
        print("Steps: 0")
        return

    # Criar uma lista de posicoes por visitar
    fila = [(linha_vila, coluna_vila)]

    # Guardar o caminho que permite chegar a cada posicao
    caminhos = {
        (linha_vila, coluna_vila): [(linha_vila, coluna_vila)]
    }

    # Direcoes: Norte, Este, Sul e Oeste
    direcoes = [
        (-1, 0),
        (0, 1),
        (1, 0),
        (0, -1)
    ]

    # Algoritmo BFS
    while fila:

        # Retirar a primeira posicao da fila
        linha, coluna = fila.pop(0)

        # Verificar as quatro direcoes
        for deslocamento_linha, deslocamento_coluna in direcoes:

            nova_linha = linha + deslocamento_linha
            nova_coluna = coluna + deslocamento_coluna

            # Verificar se a nova posicao esta dentro da matriz
            if (0 <= nova_linha < numero_linhas and
                0 <= nova_coluna < numero_colunas):

                nova_posicao = (nova_linha, nova_coluna)

                # Verificar se ja foi visitada
                if nova_posicao not in caminhos:

                    novo_valor = matriz[nova_linha][nova_coluna]

                    # Apenas podemos passar por L ou M
                    if 0 <= novo_valor <= 39:

                        # Guardar o novo caminho
                        novo_caminho = caminhos[(linha, coluna)] + [nova_posicao]

                        caminhos[nova_posicao] = novo_caminho

                        # Verificar se chegamos a uma fronteira
                        if (nova_linha == 0 or
                            nova_linha == numero_linhas - 1 or
                            nova_coluna == 0 or
                            nova_coluna == numero_colunas - 1):

                            print("Route:", " -> ".join(str(posicao) for posicao in novo_caminho))
                            print("Steps:", len(novo_caminho) - 1)
                            return

                        # Adicionar a posicao a fila
                        fila.append(nova_posicao)

    # Se nao foi encontrado nenhum caminho
    print("No safe route")
