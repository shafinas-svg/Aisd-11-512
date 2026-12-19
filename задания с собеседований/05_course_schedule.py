from collections import deque


class Solution:
    def canFinish(self, numCourses, prerequisites):
        graph = [[] for _ in range(numCourses)]
        degree = [0] * numCourses
        for course, required in prerequisites:
            graph[required].append(course)
            degree[course] += 1

        queue = deque(i for i in range(numCourses) if degree[i] == 0)
        finished = 0
        while queue:
            course = queue.popleft()
            finished += 1
            for other in graph[course]:
                degree[other] -= 1
                if degree[other] == 0:
                    queue.append(other)

        return finished == numCourses
