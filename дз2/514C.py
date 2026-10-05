from collections import defaultdict

MOD1 = 10 ** 9 + 7
MOD2 = 10 ** 9 + 9
BASE = 31


def get_hash(s):
    h1 = 0
    h2 = 0

    for c in s:
        value = ord(c) - ord('a') + 1

        h1 = (h1 * BASE + value) % MOD1
        h2 = (h2 * BASE + value) % MOD2

    return h1, h2


n, m = map(int, input().split())

words = []
queries = []

max_length = 0

for _ in range(n):
    s = input().strip()
    words.append(s)
    max_length = max(max_length, len(s))

for _ in range(m):
    s = input().strip()
    queries.append(s)
    max_length = max(max_length, len(s))


power1 = [1] * (max_length + 1)
power2 = [1] * (max_length + 1)

for i in range(1, max_length + 1):
    power1[i] = power1[i - 1] * BASE % MOD1
    power2[i] = power2[i - 1] * BASE % MOD2


table = defaultdict(set)

for s in words:
    h1, h2 = get_hash(s)
    table[len(s)].add((h1, h2))


for s in queries:
    length = len(s)

    if length not in table:
        print("NO")
        continue

    h1, h2 = get_hash(s)

    found = False

    for i in range(length):
        old_value = ord(s[i]) - ord('a') + 1

        degree = length - i - 1

        for c in "abc":
            if c == s[i]:
                continue

            new_value = ord(c) - ord('a') + 1
            difference = new_value - old_value

            new_h1 = (
                h1 + difference * power1[degree]
            ) % MOD1

            new_h2 = (
                h2 + difference * power2[degree]
            ) % MOD2

            if (new_h1, new_h2) in table[length]:
                found = True
                break

        if found:
            break

    if found:
        print("YES")
    else:
        print("NO")