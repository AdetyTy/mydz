def matrix_product(mat_a, mat_b):
    if not mat_a:
        return []
    if not mat_b:
        raise ValueError("matrices cannot be multiplied")
    inner_a = len(mat_a[0])
    if inner_a != len(mat_b):
        raise ValueError("matrices cannot be multiplied")
    columns = list(zip(*mat_b))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in mat_a]


def matrix_pretty_print(mat):
    if not mat:
        return ""
    width = max(len(str(value)) for row in mat for value in row)
    cell_width = width + 2
    border = "-" * (len(mat[0]) * (cell_width + 1) + 1)
    lines = [border]
    for row in mat:
        cells = "|".join(f" {str(value):>{width}} " for value in row)
        lines.append(f"|{cells}|")
        lines.append(border)
    return "\n".join(lines)
