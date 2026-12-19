from heapq import heappop, heappush


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists):
        heap = []
        for i, node in enumerate(lists):
            if node is not None:
                # При равных значениях сравниваются номера списков.
                heappush(heap, (node.val, i, node))

        head = ListNode()
        tail = head
        while heap:
            value, i, node = heappop(heap)
            tail.next = node
            tail = node
            if node.next is not None:
                heappush(heap, (node.next.val, i, node.next))

        return head.next
