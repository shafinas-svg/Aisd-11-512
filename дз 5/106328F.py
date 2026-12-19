import sys
from decimal import Decimal, getcontext, MAX_PREC, MAX_EMAX

MOD = 998244353
getcontext().prec = MAX_PREC
getcontext().Emax = MAX_EMAX


def pack(a):
    # В каждом блоке 24 цифры. Коэффициент произведения меньше 10^23,
    # поэтому при умножении переносов между блоками не будет.
    return Decimal(''.join(str(x).zfill(24) for x in a))


def multiply(a, b, start, end):
    digits = str(pack(a) * pack(b)).zfill(24 * (len(a) + len(b) - 1))
    return [int(digits[i:i + 24]) % MOD for i in range(24 * start, 24 * end, 24)]


def inverse(p):
    b = [1]
    while len(b) < len(p):
        m = len(b)
        n = min(2 * m, len(p))
        # Первые m коэффициентов p*b уже равны 1, 0, ..., 0.
        # Следующие исправляем по формуле b + b*(1 - p*b).
        error = multiply(p[:n], b, m, n)
        correction = multiply(b, error, 0, n - m)
        b.extend((-x) % MOD for x in correction)
    return b


def solve():
    t = int(sys.stdin.readline())
    queries = [int(sys.stdin.readline()) for _ in range(t)]
    limit = max(queries)

    # Вероятность вернуться за 2k шагов равна (C(2k, k) / 4^k)^2.
    p = [1]
    for k in range(1, limit // 2 + 1):
        ratio = (2 * k - 1) * pow(2 * k, -1, MOD) % MOD
        p.append(p[-1] * ratio * ratio % MOD)

    # Группируем пути по первому посещению конечной клетки.
    # Для вероятности q[i] открыть новую клетку на шаге i получаем
    # q[i] + p[1]*q[i-2] + p[2]*q[i-4] + ... = 1.
    b = inverse(p)
    answer = [1]
    q = 1
    for i in range(1, limit + 1):
        if i % 2 == 0:
            q = (q + b[i // 2]) % MOD
        answer.append((answer[-1] + q) % MOD)

    sys.stdout.write('\n'.join(str(answer[n]) for n in queries))


solve()
