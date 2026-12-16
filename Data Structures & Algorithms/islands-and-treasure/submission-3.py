from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # what would be a suitable strategy? 
        # i think we iterate for each time we find a treasure 0,
        # then we do a search to see each inf, if the dist is less than the cell value, then replace.
        # iterate 
        # visited = set()

        # def modify_grid(i, j, dist):
        #     if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]) or grid[i][j] == -1 or (i, j) in visited:
        #         return
        #     if grid[i][j] != 0 and dist < grid[i][j]:
        #         grid[i][j] = dist
        #     visited.add((i, j))
        #     modify_grid(i+1, j, dist+1)
        #     modify_grid(i-1, j, dist+1)
        #     modify_grid(i, j+1, dist+1)
        #     modify_grid(i, j-1, dist+1)
        #     
        # for row in range(len(grid)):
        #     for col in range(len(grid[0])):
        #         if grid[row][col] == 0:
        #             visited = set()
        #             modify_grid(row, col, 0)
        # This doesnt work because dfs doesnt search in order of distance.
        # ok we are talking about multi-source BFS
        treasures = deque([])
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    treasures.append((row, col))
        

        while treasures:
            i, j = treasures.popleft()
            if i+1 < len(grid) and grid[i+1][j] == 2147483647:
                grid[i+1][j] = grid[i][j]+1
                treasures.append((i+1, j))
            if i-1 >= 0 and grid[i-1][j] == 2147483647:
                grid[i-1][j] = grid[i][j]+ 1
                treasures.append((i-1, j))
            if j+1 < len(grid[0]) and grid[i][j+1] == 2147483647:
                grid[i][j+1] = grid[i][j]+ 1
                treasures.append((i, j+1))
            if j-1 >= 0 and grid[i][j-1] == 2147483647:
                grid[i][j-1] =  grid[i][j]+1 
                treasures.append((i, j-1))
            