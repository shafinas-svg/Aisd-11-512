import sys

BLOCK = 256


def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    pos_a = [0] * (n + 1)
    for i, value in enumerate(map(int, read().split())):
        pos_a[value] = i

    # p[i] — позиция в a элемента b[i], inv — обратная перестановка.
    p = [pos_a[v] for v in map(int, read().split())]
    inv = [0] * n
    size = (n + BLOCK - 1) // BLOCK
    # pref[x][y] — сколько элементов блока x в b стоят в a до y * BLOCK.
    pref = [[0] * (size + 1) for _ in range(size)]
    for i, v in enumerate(p):
        inv[v] = i
        pref[i // BLOCK][v // BLOCK + 1] += 1
    for row in pref:
        for j in range(size):
            row[j + 1] += row[j]

    answers = []
    for _ in range(m):
        q = list(map(int, read().split()))
        if q[0] == 2:
            i, j = q[1] - 1, q[2] - 1
            u, v = p[i], p[j]
            x, y = i // BLOCK, j // BLOCK
            if x != y:
                # Меняются только границы между позициями u и v.
                if u > v:
                    x, y = y, x
                left, right = pref[x], pref[y]
                for k in range(min(u, v) // BLOCK + 1, max(u, v) // BLOCK + 1):
                    left[k] -= 1
                    right[k] += 1
            p[i], p[j] = v, u
            inv[u], inv[v] = j, i
            continue

        # Отрезки с нуля, правые границы не включаются.
        la, ra, lb, rb = q[1] - 1, q[2], q[3] - 1, q[4]
        count = 0
        # Сначала учитываем неполные блоки b.
        while lb < rb and lb % BLOCK:
            count += int(la <= p[lb] < ra)
            lb += 1
        while lb < rb and rb % BLOCK:
            rb -= 1
            count += int(la <= p[rb] < ra)
        if lb < rb:
            # Для оставшейся части b проверяем края a через inv.
            while la < ra and la % BLOCK:
                count += int(lb <= inv[la] < rb)
                la += 1
            while la < ra and ra % BLOCK:
                ra -= 1
                count += int(lb <= inv[ra] < rb)
            if la < ra:
                start, end = la // BLOCK, ra // BLOCK
                for x in range(lb // BLOCK, rb // BLOCK):
                    row = pref[x]
                    count += row[end] - row[start]
        answers.append(str(count))
    sys.stdout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
