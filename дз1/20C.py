import heapq
import sys


def solve():
    input = sys.stdin.buffer.readline
    n, m = map(int, input().split())
    graph = [[] for _ in range(n + 1)]

    for _ in range(m):
        u, v, weight = map(int, input().split())
        graph[u].append((v, weight))
        graph[v].append((u, weight))

    distance = [float("inf")] * (n + 1)
    parent = [-1] * (n + 1)
    distance[1] = 0
    heap = [(0, 1)]

    while heap:
        current_distance, vertex = heapq.heappop(heap)

        # В куче могут оставаться записи со старым расстоянием.
        if current_distance != distance[vertex]:
            continue
        if vertex == n:
            break

        for neighbor, weight in graph[vertex]:
            new_distance = current_distance + weight
            if new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                parent[neighbor] = vertex
                heapq.heappush(heap, (new_distance, neighbor))

    if distance[n] == float("inf"):
        print(-1)
        return

    # По родителям идём от последней вершины к первой.
    path = []
    vertex = n
    while vertex != -1:
        path.append(vertex)
        vertex = parent[vertex]

    print(*reversed(path))


if __name__ == "__main__":
    solve()
