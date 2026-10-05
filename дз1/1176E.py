import sys
from collections import deque


def solve():
    input = sys.stdin.buffer.readline
    t = int(input())
    answers = []

    for _ in range(t):
        n, m = map(int, input().split())
        graph = [[] for _ in range(n + 1)]

        for _ in range(m):
            u, v = map(int, input().split())
            graph[u].append(v)
            graph[v].append(u)

        color = [-1] * (n + 1)
        groups = [[1], []]
        color[1] = 0
        queue = deque([1])

        while queue:
            v = queue.popleft()
            for u in graph[v]:
                if color[u] == -1:
                    # Разные цвета нужны у вершины и её родителя в BFS.
                    color[u] = 1 - color[v]
                    groups[color[u]].append(u)
                    queue.append(u)

        chosen = groups[0] if len(groups[0]) <= len(groups[1]) else groups[1]
        answers.append(str(len(chosen)))
        answers.append(" ".join(map(str, chosen)))

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    solve()
