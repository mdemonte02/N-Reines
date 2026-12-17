import tkinter as tk
from solver import solve_n_queens, get_queen_positions


def draw_board(canvas, n, positions):
    canvas.delete("all")

    size = 500 / n

    # Dessin des cases de l'échiquier
    for row in range(n):
        for col in range(n):
            x1 = col * size
            y1 = row * size
            x2 = x1 + size
            y2 = y1 + size

            if (row + col) % 2 == 0:
                color = "#F0D9B5"
            else:
                color = "#B58863"

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline=color
            )

    # Placement des reines au centre des cases
    for row, col in positions:
        x = col * size + size / 2
        y = row * size + size / 2

        canvas.create_text(
            x, y,
            text="♛",
            font=("Segoe UI Symbol", int(size * 0.65)),
            fill="black"
        )


def launch_interface():
    window = tk.Tk()

    window.title("Résolveur des n reines")
    window.geometry("600x650")
    window.resizable(False, False)

    def solve():
        # Vérification de la saisie
        try:
            n = int(entry.get())

            if n < 1 or n > 50:
                raise ValueError

        except ValueError:
            canvas.delete("all")
            result_label.config(
                text="Veuillez entrer un entier entre 1 et 50.",
                fg="red"
            )
            return

        model = solve_n_queens(n)

        # Affichage du résultat de la résolution
        if model is None:
            draw_board(canvas, n, [])
            result_label.config(
                text="Aucune solution.",
                fg="red"
            )
        else:
            positions = get_queen_positions(model, n)
            draw_board(canvas, n, positions)

            result_label.config(
                text=f"Solution trouvée pour {n} reines.",
                fg="green"
            )

    label = tk.Label(window, text="Nombre de reines :")
    label.pack(pady=5)

    entry = tk.Entry(window)
    entry.insert(0, "8")
    entry.pack(pady=5)

    button = tk.Button(window, text="Résoudre", command=solve)
    button.pack(pady=5)

    result_label = tk.Label(window, text="")
    result_label.pack(pady=5)

    canvas = tk.Canvas(window, width=500, height=500)
    canvas.pack(pady=10)

    draw_board(canvas, 8, [])

    window.mainloop()
