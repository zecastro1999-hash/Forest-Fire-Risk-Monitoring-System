# Tarefa 2: Display — Tiago Ribeiro (Nº 55252)


def formatar_matriz(matrix):
    """Formata a matriz alinhada à direita em colunas de largura uniforme ('--' para -1)."""
    formatted_rows = []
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


def display_matrix(header, matrix):
    """Imprime a matriz alinhada à direita em colunas de largura uniforme."""
    if not matrix or not matrix[0]:
        print("Error: no matrix loaded.")
        return

    region, date_str, time_str = header
    print(f"=== {region} ({date_str} {time_str}) ===")
    print(formatar_matriz(matrix))


if __name__ == "__main__":
    exemplo_cabecalho = ("Valbom", "2026/07/14", "15:30")
    exemplo_matriz = [
        [12, 18, 25, -1, 67, 88, 72, 80],
        [8, 14, 33, -1, 75, 90, 78, 75],
        [5, 11, 38, 22, 81, 85, 67, 68],
        [9, -1, -1, -1, -1, 28, -1, -1],
        [6, 13, 35, 58, 62, 77, 41, 19],
        [3, 7, 21, 44, 69, 83, 55, 26],
    ]
    display_matrix(exemplo_cabecalho, exemplo_matriz)
