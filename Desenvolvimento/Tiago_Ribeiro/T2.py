def formatar_matriz(matrix: list[list[int]]) -> str:
    """
    Formata a matriz alinhada à direita em colunas de largura uniforme,
    substituindo células não combustíveis (-1) por '--'.
    """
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

    lines = []
    for formatted_row in formatted_rows:
        lines.append(" ".join(cell.rjust(max_width) for cell in formatted_row))
    return "\n".join(lines)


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
    print(formatar_matriz(matrix))
    print()