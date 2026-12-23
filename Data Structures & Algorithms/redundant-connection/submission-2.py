class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
    # we need to find where the cycle is right? A cycle can appear within a n nodes.
    # once there exists a path that does have a loop, look at the path and parse through the connection that comes last.

        graph = {i+1:[] for i in range(len(edges))}
        for edge1, edge2 in edges:
            graph[edge1].append(edge2)
            graph[edge2].append(edge1)
        visited = set()
        path = []
        cycle = set()
    
        def dfs(node, parent):
            nonlocal cycle
            if node in visited:
                cycle = set(path[path.index(node):])
                return False
            visited.add(node)
            path.append(node)
            for nei in graph[node]:
                if nei != parent: 
                    if dfs(nei, node) == False:
                        return False
            visited.remove(node)
            path.pop()
            return True
    
        dfs(1, -1)
        for idx in range(len(edges)-1, -1, -1):
            edge1, edge2 = edges[idx]
            if edge1 in cycle and edge2 in cycle:
                return [edge1, edge2]
            elif edge2 in cycle and edge1 in cycle:
                return [edge1, edge2]
