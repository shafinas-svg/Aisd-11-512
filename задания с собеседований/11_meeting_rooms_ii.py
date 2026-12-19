from heapq import heappop, heappush


class Solution:
    def minMeetingRooms(self, intervals):
        ends = []
        rooms = 0
        for start, end in sorted(intervals):
            while ends and ends[0] <= start:
                heappop(ends)
            heappush(ends, end)
            rooms = max(rooms, len(ends))
        return rooms
