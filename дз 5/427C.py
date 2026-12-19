import sys


def finish_order(graph):
    used = [False] * len(graph)
    order = []
    for start in range(len(graph)):
        if used[start]:
            continue
        stack = [start]
        while stack:
            v = stack.pop()
            if v < 0:
                order.append(-v - 1)
            elif not used[v]:
                used[v] = True
                # Отрицательное число отмечает выход из вершины после обхода соседей.
                stack.append(-v - 1)
                for u in graph[v]:
                    if not used[u]:
                        stack.append(u)
    return order


def solve():
    read = sys.stdin.buffer.readline
    n = int(read())
    cost = list(map(int, read().split()))
    graph = [[] for _ in range(n)]
    rev = [[] for _ in range(n)]
    for _ in range(int(read())):
        a, b = map(int, read().split())
        graph[a - 1].append(b - 1)
        rev[b - 1].append(a - 1)

    total = 0
    ways = 1
    used = [False] * n
    for start in reversed(finish_order(graph)):
        if used[start]:
            continue
        stack = [start]
        used[start] = True
        prices = []
        while stack:
            v = stack.pop()
            prices.append(cost[v])
            for u in rev[v]:
                if not used[u]:
                    used[u] = True
                    stack.append(u)

        best = min(prices)
        total += best
        ways = ways * prices.count(best) % 1000000007

    print(total, ways)


solve()
