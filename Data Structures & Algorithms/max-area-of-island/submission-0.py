class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        count = 0
        visited = set()
        
        def dfs(i, j):
            nonlocal count
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == 0 or (i, j) in visited:
                return

            visited.add((i, j))
            count += 1
            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j+1)
            dfs(i, j-1)
                
        
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    count = 0
                    dfs(row, col)
                    max_area = max(count, max_area)
    
        
        return max_area