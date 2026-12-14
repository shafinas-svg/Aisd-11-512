from random import Random
from experiment import compare, run_threads


def multiply_rows(a, columns, left, right):
    rows = []
    for i in range(left, right):
        row = []
        for column in columns:
            # Элемент произведения равен сумме попарных произведений.
            value = 0
            for x, y in zip(a[i], column):
                value += x * y
            row.append(value)
        rows.append(row)
    return rows


def multiply(a, b):
    columns = list(zip(*b))
    return multiply_rows(a, columns, 0, len(a))


def parallel_multiply(a, b, workers):
    columns = list(zip(*b))

    def process(left, right):
        return multiply_rows(a, columns, left, right)

    parts = run_threads(0, len(a), workers, process)
    result = []
    for rows in parts:
        result.extend(rows)
    return result


if __name__ == "__main__":
    random = Random(42)
    for n in (100, 300, 500):
        a = [[random.randint(0, 9) for j in range(n)] for i in range(n)]
        b = [[random.randint(0, 9) for j in range(n)] for i in range(n)]

        print(f"Матрицы {n} × {n}")
        c = compare(lambda: multiply(a, b),
                    lambda workers: parallel_multiply(a, b, workers))
        print("Первые пять элементов первой строки", c[0][:5])
        print()
