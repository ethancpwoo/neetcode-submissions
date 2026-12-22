from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # There has to be only 1 way to each node right? 
        # so if there are two ways to reach a node from a certain node, then there is a cycle.

        graph = {i: [] for i in range(n)} 
        for srt, end in edges: 
            graph[srt].append(end)
            graph[end].append(srt)
        path = set()

        def dfs(node, parent):
            if node in path:
                return False
            path.add(node)
            for nei in graph[node]:
                if nei != parent:
                    if dfs(nei, node) == False:
                        return False
            return True
        
        return (dfs(0, -1) and len(path) == n)
