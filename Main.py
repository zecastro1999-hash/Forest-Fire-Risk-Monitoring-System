from Tiago_Ribeiro.T2 import display_matrix
from José_Castro.T1 import tarefa_load


def main():
    header = None
    matrix = None

    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Carregar ficheiro")
        print("2. Mostrar matriz (Display)")
        print("0. Sair")

        option = input("Escolha uma opção: ").strip()

        if option == "1":
            # Aqui entra a chamada à Tarefa 1 (do José Castro)
            # Exemplo: header, matrix = load_file(...)
            header, matrix = tarefa_load(header, matrix)
            print("Ficheiro carregado com sucesso.")

        elif option == "2":
            if matrix is None or header is None:
                print("Aviso: Carregue primeiro um ficheiro através da opção 1.")
            else:
                display_matrix(header, matrix)

        elif option == "0":
            print("A sair...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()