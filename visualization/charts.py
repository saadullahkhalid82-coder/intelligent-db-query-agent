import matplotlib.pyplot as plt


def visualize(columns: list[str], rows: list[tuple]) -> None:
    if len(columns) != 2:
        return

    x = [row[0] for row in rows]
    y = [row[1] for row in rows]

    plt.bar(x, y)
    plt.xlabel(columns[0])
    plt.ylabel(columns[1])
    plt.title("Query Result")
    plt.tight_layout()
    plt.show()
