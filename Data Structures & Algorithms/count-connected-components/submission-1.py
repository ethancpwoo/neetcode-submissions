class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i:[] for i in range(n)}
        not_visit = [i for i in range(n)] 
        for edge1, edge2 in edges:
            graph[edge1].append(edge2)
            graph[edge2].append(edge1)
        n_graph = 0
        visited = set()

        def dfs(node):
            if node in visited: 
                return
            visited.add(node)
            for nei in graph[node]:
                dfs(nei)
                
        for node in range(n): 
            if node not in visited:
                dfs(node)
                n_graph += 1
        
        return n_graph
             
            