from collections import deque
from string import ascii_lowercase


def alphabet(names):
    graph = {c: set() for c in ascii_lowercase}
    degree = {c: 0 for c in ascii_lowercase}

    for first, second in zip(names, names[1:]):
        for a, b in zip(first, second):
            if a != b:
                if b not in graph[a]:
                    graph[a].add(b)
                    degree[b] += 1
                break
        else:
            # Более длинное слово не может идти перед своим префиксом.
            if len(first) > len(second):
                return "Impossible"

    queue = deque(c for c in ascii_lowercase if degree[c] == 0)
    order = []
    while queue:
        a = queue.popleft()
        order.append(a)
        for b in graph[a]:
            degree[b] -= 1
            if degree[b] == 0:
                queue.append(b)

    if len(order) != 26:
        return "Impossible"
    return "".join(order)


n = int(input())
names = [input().strip() for _ in range(n)]
print(alphabet(names))
