from heapq import heappop, heappush


class MedianFinder:
    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num):
        # Меняем знак, чтобы на вершине левой кучи был максимум.
        if not self.left or num <= -self.left[0]:
            heappush(self.left, -num)
        else:
            heappush(self.right, num)

        if len(self.left) > len(self.right) + 1:
            heappush(self.right, -heappop(self.left))
        elif len(self.right) > len(self.left):
            heappush(self.left, -heappop(self.right))

    def findMedian(self):
        if len(self.left) > len(self.right):
            return -self.left[0]
        return (-self.left[0] + self.right[0]) / 2
