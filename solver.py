from pysat.solvers import Solver


# Identifiant unique de chaque case
def get_variable(row, col, n):
    return row * n + col + 1


# Au maximum une reine par ligne
def row_constraints(n):
    clauses = []

    for row in range(n):
        for col1 in range(n):
            for col2 in range(col1 + 1, n):
                x = get_variable(row, col1, n)
                y = get_variable(row, col2, n)

                # Non (X et Y) devient (Non X ou Non Y)
                clauses.append([-x, -y])

    return clauses


# Au maximum une reine par colonne
def column_constraints(n):
    clauses = []

    for col in range(n):
        for row1 in range(n):
            for row2 in range(row1 + 1, n):
                x = get_variable(row1, col, n)
                y = get_variable(row2, col, n)

                clauses.append([-x, -y])

    return clauses


# Vérification des diagonales dans les deux directions
def diagonal_constraints(n):
    clauses = []

    for row in range(n):
        for col in range(n):
            x = get_variable(row, col, n)

            for d in range(1, n - row):
                if col + d < n:
                    y = get_variable(row + d, col + d, n)
                    clauses.append([-x, -y])

                if col - d >= 0:
                    y = get_variable(row + d, col - d, n)
                    clauses.append([-x, -y])

    return clauses


# Au moins une reine par ligne
def existence_constraints(n):
    clauses = []

    for row in range(n):
        clause = []

        for col in range(n):
            x = get_variable(row, col, n)
            clause.append(x)

        clauses.append(clause)

    return clauses


# Regroupement des contraintes sous forme CNF
def generate_cnf(n):
    clauses = []

    clauses.extend(row_constraints(n))
    clauses.extend(column_constraints(n))
    clauses.extend(diagonal_constraints(n))
    clauses.extend(existence_constraints(n))

    return clauses


# Recherche d'une solution avec PySAT
def solve_n_queens(n):
    if n < 1:
        raise ValueError("n doit être supérieur ou égal à 1")

    clauses = generate_cnf(n)

    with Solver(bootstrap_with=clauses) as solver:
        if solver.solve():
            return solver.get_model()

    return None


# Conversion des variables positives en coordonnées
def get_queen_positions(model, n):
    if model is None:
        return None

    positions = []

    for variable in model:
        if 0 < variable <= n * n:
            row = (variable - 1) // n
            col = (variable - 1) % n

            positions.append((row, col))

    return positions
