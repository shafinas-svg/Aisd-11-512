from random import Random
from experiment import compare, run_threads


def calculate(numbers, left, right, low, high):
    total = 0
    smallest = largest = numbers[left]
    count = 0
    for i in range(left, right):
        x = numbers[i]
        total += x
        if x < smallest:
            smallest = x
        if x > largest:
            largest = x
        if low <= x <= high:
            count += 1
    return total, smallest, largest, count


def parallel_stats(numbers, low, high, workers):
    def process(left, right):
        return calculate(numbers, left, right, low, high)

    parts = run_threads(0, len(numbers), min(workers, len(numbers)), process)
    totals, minimums, maximums, counts = zip(*parts)
    return sum(totals), min(minimums), max(maximums), sum(counts)


if __name__ == "__main__":
    n = 5_000_000
    low, high = -20, 20
    random = Random(42)
    numbers = [random.randint(-100, 100) for _ in range(n)]

    print(f"Размер массива {n}, диапазон [{low}, {high}]")
    total, smallest, largest, count = compare(
        lambda: calculate(numbers, 0, n, low, high),
        lambda workers: parallel_stats(numbers, low, high, workers),
        workers=(1, 2, 4, 8)
    )
    print("Сумма", total)
    print("Минимум", smallest)
    print("Максимум", largest)
    print("В диапазоне", count)
