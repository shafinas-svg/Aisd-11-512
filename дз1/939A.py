import sys


def solve():
    input = sys.stdin.buffer.readline
    n = int(input())
    likes = [0] + list(map(int, input().split()))

    for first in range(1, n + 1):
        second = likes[first]
        third = likes[second]

        # Проверяем цикл first -> second -> third -> first.
        if likes[third] == first:
            print("YES")
            return

    print("NO")


if __name__ == "__main__":
    solve()
