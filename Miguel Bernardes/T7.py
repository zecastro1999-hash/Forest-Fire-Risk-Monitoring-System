
def tarefa_torre_vigia(matriz, K=None):

    # Obter o numero de linhas e colunas
    numero_linhas = len(matriz)
    numero_colunas = len(matriz[0])

    # Pedir K ao utilizador se não tiver sido passado por parâmetro
    if K is None:
        entrada = input("Window size K: ").strip()
        try:
            K = int(entrada)
        except ValueError:
            print(f"Invalid K: it must be odd, at least 1 and at most {min(numero_linhas, numero_colunas)}.")
            return

    # Verificar se K e valido
    if K < 1 or K % 2 == 0 or K > numero_linhas or K > numero_colunas:
        print(f"Invalid K: it must be odd, at least 1 and at most {min(numero_linhas, numero_colunas)}.")
        return

    # Guardar a melhor media encontrada
    melhor_media = None

    # Guardar a posicao do inicio da melhor janela
    melhor_linha = 0
    melhor_coluna = 0

    # Percorrer todas as janelas possiveis
    for linha in range(numero_linhas - K + 1):

        for coluna in range(numero_colunas - K + 1):

            soma = 0
            quantidade = 0

            # Percorrer as celulas da janela K x K
            for i in range(linha, linha + K):

                for j in range(coluna, coluna + K):

                    valor = matriz[i][j]

                    # Ignorar celulas nao combustiveis
                    if valor != -1:
                        soma += valor
                        quantidade += 1

            # Verificar se a janela tem celulas combustiveis
            if quantidade > 0:

                # Calcular a media
                media = soma / quantidade

                # Comparar as medias arredondadas a 2 casas decimais
                media_arredondada = round(media, 2)

                if (melhor_media is None or
                    media_arredondada > melhor_media):

                    melhor_media = media_arredondada
                    melhor_linha = linha
                    melhor_coluna = coluna

    # Verificar se foi encontrada alguma janela valida
    if melhor_media is None:
        print("No suitable location.")
        return

    # Calcular o centro da janela
    centro_linha = melhor_linha + K // 2
    centro_coluna = melhor_coluna + K // 2

    # Apresentar o resultado
    print("Watchtower at ({}, {})".format(
        centro_linha, centro_coluna))

    print("Average of the window: {:.2f}".format(melhor_media))
