import sys


def solve():
    read = sys.stdin.readline
    m = int(read())
    ids = {}
    friends = []
    for _ in range(m):
        a, b = read().split()
        for name in (a, b):
            if name not in ids:
                ids[name] = len(friends)
                friends.append([])
        u, v = ids[a], ids[b]
        friends[u].append(v)
        friends[v].append(u)

    n = len(friends)
    print(n)
    for name, u in ids.items():
        if len(friends[u]) == 1:
            v = friends[u][0]
            # Если мы с другом знаем только друг друга, у всех кандидатов по 0 общих друзей.
            if len(friends[v]) == 1:
                print(name, n - 2)
            else:
                print(name, len(friends[v]) - 1)
            continue

        common = [0] * n
        for v in friends[u]:
            for w in friends[v]:
                common[w] += 1

        common[u] = -1
        for v in friends[u]:
            common[v] = -1

        best = max(common)
        if best == -1:
            print(name, 0)
        else:
            print(name, common.count(best))


solve()
