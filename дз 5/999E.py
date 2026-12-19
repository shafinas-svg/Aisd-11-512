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
    n, m, s = map(int, read().split())
    graph = [[] for _ in range(n)]
    rev = [[] for _ in range(n)]
    for _ in range(m):
        a, b = map(int, read().split())
        graph[a - 1].append(b - 1)
        rev[b - 1].append(a - 1)

    component = [-1] * n
    count = 0
    for start in reversed(finish_order(graph)):
        if component[start] != -1:
            continue
        stack = [start]
        component[start] = count
        while stack:
            v = stack.pop()
            for u in rev[v]:
                if component[u] == -1:
                    component[u] = count
                    stack.append(u)
        count += 1

    # После сжатия графа ищем компоненты без входящих дорог.
    incoming = [False] * count
    for v in range(n):
        for u in graph[v]:
            if component[v] != component[u]:
                incoming[component[u]] = True

    capital = component[s - 1]
    answer = 0
    for i in range(count):
        if not incoming[i] and i != capital:
            answer += 1
    print(answer)


solve()
