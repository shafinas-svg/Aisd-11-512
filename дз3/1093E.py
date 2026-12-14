import sys
from array import array
from bisect import bisect_left, bisect_right, insort


class KDTree:
    def __init__(self, positions):
        self.n = len(positions) - 1
        # Делим область пополам по очереди по x и по y.
        # Выбираем число листьев так, чтобы в среднем в листе было до 12 точек.
        self.limit = 1
        while self.limit * 12 < self.n:
            self.limit *= 2

        self.middle = [0] * self.limit
        self.left_values = [[] for _ in range(self.limit)]
        self.leaves = [[] for _ in range(self.limit)]
        self.build(1, 1, self.n, 1, self.n)
        for x in range(1, self.n + 1):
            self.change(x, positions[x], "build")
        for i, values in enumerate(self.left_values):
            values.sort()
            # Большие списки компактнее хранить в массиве целых чисел.
            if len(values) > 1024:
                self.left_values[i] = array("I", values)

    def build(self, node, x1, x2, y1, y2):
        if node >= self.limit:
            return
        mid = (x1 + x2) // 2
        self.middle[node] = mid
        # При переходе на следующий уровень меняем оси местами.
        self.build(2 * node, y1, y2, x1, mid)
        self.build(2 * node + 1, y1, y2, mid + 1, x2)

    def change(self, x, y, action, node=1):
        while node < self.limit:
            if x <= self.middle[node]:
                # В левой половине храним вторые координаты по порядку.
                values = self.left_values[node]
                if action == "build":
                    values.append(y)
                elif action == "add":
                    insort(values, y)
                else:
                    values.pop(bisect_left(values, y))
                node = 2 * node
            else:
                node = 2 * node + 1
            x, y = y, x

        leaf = self.leaves[node - self.limit]
        if action == "remove":
            leaf.remove((x, y))
        else:
            leaf.append((x, y))

    def swap(self, x1, y1, x2, y2):
        # Пока обе точки в одной половине, набор координат не меняется.
        node = 1
        while node < self.limit:
            mid = self.middle[node]
            if (x1 <= mid) != (x2 <= mid):
                break
            node = 2 * node + (x1 > mid)
            x1, y1 = y1, x1
            x2, y2 = y2, x2

        self.change(x1, y1, "remove", node)
        self.change(x2, y2, "remove", node)
        self.change(x1, y2, "add", node)
        self.change(x2, y1, "add", node)

    def prefix(self, x, y):
        # Считаем точки в прямоугольнике от (1, 1) до (x, y).
        if x == 0 or y == 0:
            return 0
        # В каждой строке и каждом столбце ровно одна точка.
        if x == self.n or y == self.n:
            return min(x, y)

        node = 1
        count = 0
        while node < self.limit:
            if x <= self.middle[node]:
                node = 2 * node
            else:
                # Левая часть целиком подходит по x, проверяем только y.
                count += bisect_right(self.left_values[node], y)
                node = 2 * node + 1
            x, y = y, x

        for a, b in self.leaves[node - self.limit]:
            if a <= x and b <= y:
                count += 1
        return count


def main():
    read = sys.stdin.buffer.readline
    n, m = map(int, read().split())
    a = list(map(int, read().split()))
    b = list(map(int, read().split()))

    pos_a = [0] * (n + 1)
    for i, value in enumerate(a, 1):
        pos_a[value] = i

    # Точка (i, pos[i]) задаёт позиции одного числа в b и в a.
    pos = [0] + [pos_a[value] for value in b]
    tree = KDTree(pos)
    for _ in range(m):
        query = list(map(int, read().split()))
        if query[0] == 1:
            _, la, ra, lb, rb = query
            answer = (tree.prefix(rb, ra) - tree.prefix(lb - 1, ra)
                      - tree.prefix(rb, la - 1) + tree.prefix(lb - 1, la - 1))
            print(answer)
        else:
            _, i, j = query
            tree.swap(i, pos[i], j, pos[j])
            pos[i], pos[j] = pos[j], pos[i]


if __name__ == "__main__":
    main()
