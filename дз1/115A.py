import sys


def solve():
    input = sys.stdin.buffer.readline
    n = int(input())

    children = [[] for _ in range(n + 1)]
    roots = []

    for employee in range(1, n + 1):
        manager = int(input())
        if manager == -1:
            roots.append(employee)
        else:
            children[manager].append(employee)

    # В стеке храним сотрудника и его уровень в дереве.
    stack = [(root, 1) for root in roots]
    answer = 0

    while stack:
        employee, depth = stack.pop()
        answer = max(answer, depth)

        for child in children[employee]:
            stack.append((child, depth + 1))

    print(answer)


if __name__ == "__main__":
    solve()
