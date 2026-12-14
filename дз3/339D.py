import sys


def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    size = 2 ** n
    tree = [0] * size + list(map(int, read().split()))

    # Нижний уровень объединяем через ИЛИ, следующий через XOR.
    width = size // 2
    use_or = True
    while width > 0:
        for i in range(width, 2 * width):
            left = tree[2 * i]
            right = tree[2 * i + 1]
            tree[i] = left | right if use_or else left ^ right
        width //= 2
        use_or = not use_or

    for _ in range(m):
        position, value = map(int, read().split())
        i = size + position - 1
        tree[i] = value

        # После замены пересчитываем только путь от листа к корню.
        use_or = True
        while i > 1:
            i //= 2
            left = tree[2 * i]
            right = tree[2 * i + 1]
            tree[i] = left | right if use_or else left ^ right
            use_or = not use_or
        print(tree[1])


if __name__ == "__main__":
    main()
