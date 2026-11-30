"""
207. 课程表 · Medium
https://leetcode.cn/problems/course-schedule/

思路：拓扑排序。先修课指向后续课建图，统计每门课入度；把入度为 0 的课
入队，依次出队并让后续课入度减一，减到 0 就入队。最后看能否修完所有课。

复杂度：时间 O(V + E)，空间 O(V + E)

易错点：边方向是 prerequisites[i] = [a, b] 表示 b -> a；能拓扑排序
          等价于无环，只需比较已修课程数和总课程数。
"""

from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph: list[list[int]] = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        queue: deque[int] = deque(i for i in range(numCourses) if indegree[i] == 0)
        taken = 0
        while queue:
            pre = queue.popleft()
            taken += 1
            for course in graph[pre]:
                indegree[course] -= 1
                if indegree[course] == 0:
                    queue.append(course)

        return taken == numCourses
