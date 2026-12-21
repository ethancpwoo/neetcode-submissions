from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {i:[] for i in range(numCourses)}
        for course, prereq in prerequisites:
            graph[course].append(prereq)
        
        path = set()
        visit = set() 
        output = []
        
        def dfs(course):
            if course in path:
                return False
            if course in visit:
                return True

            path.add(course)
            for prereq in graph[course]:
                if dfs(prereq) == False:
                    return False
            path.remove(course)
            visit.add(course)
            output.append(course)
            return True
        
        for course in range(numCourses):
            if dfs(course) == False: 
                return []
        
        return output 
        
        