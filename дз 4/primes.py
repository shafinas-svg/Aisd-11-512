from math import isqrt
from experiment import compare, run_threads


def sieve(n):
    prime = bytearray([1]) * (n + 1)
    prime[0] = 0
    if n >= 1:
        prime[1] = 0
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            for x in range(p * p, n + 1, p):
                prime[x] = 0
    return prime


def count_segment(left, right, primes):
    prime = bytearray([1]) * (right - left)
    for p in primes:
        if p * p >= right:
            break
        # Находим первое кратное p в сегменте и пропускаем само p.
        first = (left + p - 1) // p * p
        for x in range(max(first, p * p), right, p):
            prime[x - left] = 0
    return prime.count(1)


def parallel_count(n, workers):
    if n < 2:
        return 0
    limit = isqrt(n)
    small = sieve(limit)
    primes = [x for x in range(2, limit + 1) if small[x]]

    def process(left, right):
        return count_segment(left, right, primes)

    counts = run_threads(2, n + 1, workers, process)
    return sum(counts)


if __name__ == "__main__":
    for n in (1_000_000, 5_000_000, 10_000_000):
        print(f"N = {n}")
        count = compare(lambda: sieve(n).count(1),
                        lambda workers: parallel_count(n, workers))
        print("Количество простых чисел", count)
        print()
