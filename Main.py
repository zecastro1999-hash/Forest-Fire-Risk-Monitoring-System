from José_Castro.T1 import tarefa_load
from Tiago_Ribeiro.T2 import display_matrix
from Tiago_Ribeiro.T10 import tarefa_evolucao_multidia
from Tiago_Ribeiro.T14 import tarefa_equipas_combate


def main():
    cabecalho = None
    matriz = None

    while True:
        print("\n===== Forest Fire Risk Monitoring =====")
        print("1 - Carregar ficheiro")
        print("2 - Mostrar matriz (Display)")
        print("10 - Evolução multidia (Multi-day Evolution)")
        print("14 - Equipas de combate (Firefighting Teams)")
        print("0 - Sair")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cabecalho, matriz = tarefa_load(cabecalho, matriz)

        elif opcao == "2":
            if matriz is None or cabecalho is None:
                print("Aviso: Carregue primeiro um ficheiro através da opção 1.")
            else:
                display_matrix(cabecalho, matriz)

        elif opcao == "10":
            tarefa_evolucao_multidia()

        elif opcao == "14":
            tarefa_equipas_combate(cabecalho, matriz)

        elif opcao == "0":
            print("A sair...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()