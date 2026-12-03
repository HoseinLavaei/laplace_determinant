"""
Determinant of a square matrix using Laplace (cofactor) expansion.

    det(A) = sum_j  (-1)^(i+j) * a[i][j] * det(M_ij)

where M_ij is the minor: the matrix A with row i and column j removed.
The expansion is done along the first row (i = 0), recursively,
until we reach a 1x1 or 2x2 matrix.
"""

from fractions import Fraction


def minor(matrix, row, col):
    """Return the matrix without the given row and column."""
    return [
        [value for j, value in enumerate(r) if j != col]
        for i, r in enumerate(matrix) if i != row
    ]


def determinant(matrix, show_steps=False, depth=0):
    """Compute the determinant with Laplace expansion along the first row."""
    n = len(matrix)
    indent = "    " * depth

    # Base cases
    if n == 1:
        return matrix[0][0]
    if n == 2:
        result = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        if show_steps:
            print(f"{indent}det{matrix} = {matrix[0][0]}*{matrix[1][1]} - "
                  f"{matrix[0][1]}*{matrix[1][0]} = {result}")
        return result

    # Recursive case: expand along row 0
    total = 0
    for j in range(n):
        a = matrix[0][j]
        if a == 0:
            continue  # zero element -> term is 0, skip the work
        sign = 1 if j % 2 == 0 else -1          # (-1)^(0 + j)
        if show_steps:
            print(f"{indent}Term j={j + 1}: ({'+' if sign > 0 else '-'}1) * {a} * det(M_1{j + 1})")
        sub_det = determinant(minor(matrix, 0, j), show_steps, depth + 1)
        total += sign * a * sub_det

    if show_steps:
        print(f"{indent}=> determinant of {n}x{n} matrix = {total}")
    return total


def parse_number(text):
    """Accept integers, decimals and fractions like 3/4 (kept exact)."""
    return Fraction(text)


def read_matrix():
    """Read a square matrix from the keyboard."""
    while True:
        try:
            n = int(input("Size of the matrix (n for n x n): "))
            if n < 1:
                raise ValueError
            break
        except ValueError:
            print("Please enter a positive integer.")

    print(f"Enter {n} rows, each with {n} numbers separated by spaces:")
    matrix = []
    while len(matrix) < n:
        line = input(f"Row {len(matrix) + 1}: ").split()
        if len(line) != n:
            print(f"  Row must contain exactly {n} numbers. Try again.")
            continue
        try:
            matrix.append([parse_number(x) for x in line])
        except (ValueError, ZeroDivisionError):
            print("  Invalid number. Try again.")
    return matrix


def pretty(value):
    """Print fractions nicely (5 instead of Fraction(5, 1))."""
    if isinstance(value, Fraction) and value.denominator == 1:
        return str(value.numerator)
    return str(value)


def main():
    matrix = read_matrix()

    print("\nMatrix:")
    for row in matrix:
        print("  " + "  ".join(f"{pretty(x):>6}" for x in row))

    steps = input("\nShow expansion steps? (y/n): ").strip().lower() == "y"
    print()
    det = determinant(matrix, show_steps=steps)
    print(f"\nDeterminant = {pretty(det)}")


if __name__ == "__main__":
    main()

