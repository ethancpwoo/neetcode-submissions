class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # dfs + visited set
        visited = set()
        count = 0

        def dfs(i, j): 
            if (i, j) in visited:
                return False 
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == '0':
                return True
            visited.add((i, j))
            down = dfs(i+1, j)
            up = dfs(i-1, j)
            right = dfs(i, j+1)
            left = dfs(i, j-1)

            return (down or up or right or left)

        for r in range(len(grid)): 
            for c in range(len(grid[0])):
                if grid[r][c] == '1':
                    if dfs(r, c):
                        count += 1
        
        return count