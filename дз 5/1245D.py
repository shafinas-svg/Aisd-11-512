import sys


def solve():
    read = sys.stdin.buffer.readline
    n = int(read())
    cities = [tuple(map(int, read().split())) for _ in range(n)]
    cost = list(map(int, read().split()))
    k = list(map(int, read().split()))

    # Пока нет более дешёвого провода, строим свою станцию.
    parent = [-1] * n
    remaining = set(range(n))
    stations = []
    wires = []
    total = 0

    while remaining:
        v = min(remaining, key=lambda i: cost[i])
        remaining.remove(v)
        total += cost[v]
        if parent[v] == -1:
            stations.append(v + 1)
        else:
            wires.append((parent[v] + 1, v + 1))

        x, y = cities[v]
        for u in remaining:
            a, b = cities[u]
            distance = abs(x - a) + abs(y - b)
            price = distance * (k[v] + k[u])
            if price < cost[u]:
                cost[u] = price
                parent[u] = v

    print(total)
    print(len(stations))
    print(*stations)
    print(len(wires))
    for a, b in wires:
        print(a, b)


solve()
