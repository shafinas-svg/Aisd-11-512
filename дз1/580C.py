import sys


def solve():
    input = sys.stdin.buffer.readline
    n, limit = map(int, input().split())
    cats = [0] + list(map(int, input().split()))
    graph = [[] for _ in range(n + 1)]

    for _ in range(n - 1):
        first, second = map(int, input().split())
        graph[first].append(second)
        graph[second].append(first)

    # Вершина, её родитель, число кошек подряд перед этой вершиной.
    stack = [(1, 0, 0)]
    answer = 0

    while stack:
        vertex, parent, consecutive = stack.pop()

        if cats[vertex] == 1:
            consecutive += 1
        else:
            consecutive = 0

        if consecutive > limit:
            continue

        # Корень не является рестораном, даже если у него один сосед.
        if vertex != 1 and len(graph[vertex]) == 1:
            answer += 1
            continue

        for neighbor in graph[vertex]:
            if neighbor != parent:
                stack.append((neighbor, vertex, consecutive))

    print(answer)


if __name__ == "__main__":
    solve()
