import sys


def prefix_sums(numbers):
    sums = [0]
    for x in numbers:
        sums.append(sums[-1] + x)
    return sums


def main():
    read = sys.stdin.buffer.readline
    n = int(read())
    stones = list(map(int, read().split()))
    original = prefix_sums(stones)
    ordered = prefix_sums(sorted(stones))

    m = int(read())
    for _ in range(m):
        kind, left, right = map(int, read().split())
        sums = original if kind == 1 else ordered
        # До начала отрезка находится ровно left - 1 камней.
        print(sums[right] - sums[left - 1])


if __name__ == "__main__":
    main()
