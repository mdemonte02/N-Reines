from solver import solve_n_queens, get_queen_positions
from time import perf_counter


def is_valid(positions, n):
    if len(positions) != n:
        return False

    rows = set()
    cols = set()
    diag1 = set()
    diag2 = set()

    for row, col in positions:
        if not (0 <= row < n and 0 <= col < n):
            return False

        rows.add(row)
        cols.add(col)
        diag1.add(row - col)
        diag2.add(row + col)

    return (
        len(rows) == n
        and len(cols) == n
        and len(diag1) == n
        and len(diag2) == n
    )


for n in [1, 2, 3, 4, 5, 8, 10, 15, 20]:
    start = perf_counter()

    model = solve_n_queens(n)

    if model is None:
        valid = n in [2, 3]
    else:
        positions = get_queen_positions(model, n)
        valid = n not in [2, 3] and is_valid(positions, n)

    elapsed = perf_counter() - start
    result = "OK" if valid else "ECHEC"

    print(f"n = {n} : {result} ({elapsed:.4f} s)")
