class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        from typing import List

class Solution:
    def canFinish(
        self,
        numCourses: int,
        prerequisites: List[List[int]]
    ) -> bool:
        graph = {course: [] for course in range(numCourses)}

        for course, prerequisite in prerequisites:
            graph[course].append(prerequisite)

        visiting = set()
        completed = set()

        def dfs(course: int) -> bool:
            # Found a cycle in the current recursion path
            if course in visiting:
                return False

            # This course has already been fully checked
            if course in completed:
                return True

            visiting.add(course)

            for prerequisite in graph[course]:
                if not dfs(prerequisite):
                    return False

            visiting.remove(course)
            completed.add(course)
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
