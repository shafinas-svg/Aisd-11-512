MOD1 = 10 ** 9 + 7
MOD2 = 10 ** 9 + 9
BASE = 31


def make_hash(s, mod):
    n = len(s)

    h = [0] * (n + 1)
    p = [1] * (n + 1)

    for i in range(n):
        p[i + 1] = p[i] * BASE % mod

        value = ord(s[i]) - ord('a') + 1
        h[i + 1] = (h[i] * BASE + value) % mod

    return h, p


def get_hash(h, p, left, right, mod):
    if left >= right:
        return 0

    result = h[right] - h[left] * p[right - left]
    result %= mod

    return result


t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    h1, p1 = make_hash(s, MOD1)
    h2, p2 = make_hash(s, MOD2)

    result = set()

    for i in range(n - 1):
        right_length = n - i - 2

        left1 = get_hash(h1, p1, 0, i, MOD1)
        right1 = get_hash(h1, p1, i + 2, n, MOD1)

        new_hash1 = (left1 * p1[right_length] + right1) % MOD1

        left2 = get_hash(h2, p2, 0, i, MOD2)
        right2 = get_hash(h2, p2, i + 2, n, MOD2)

        new_hash2 = (left2 * p2[right_length] + right2) % MOD2

        result.add((new_hash1, new_hash2))

    print(len(result))