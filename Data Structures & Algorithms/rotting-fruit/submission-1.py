from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten = deque([]) 
        og_fresh = 0
        new_rotten = 0
        time = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])): 
                if grid[i][j] == 2:
                    rotten.append((i,j))
                if grid[i][j] == 1:
                    og_fresh += 1

        while rotten:
            affected = False
            for _ in range(len(rotten)): 
                i, j = rotten.popleft()
                if i+1 < len(grid) and grid[i+1][j] == 1:
                    grid[i+1][j] = 2
                    new_rotten += 1
                    rotten.append((i+1, j))
                    affected = True
                if i-1 >= 0 and grid[i-1][j] == 1:
                    grid[i-1][j] = 2
                    new_rotten += 1
                    rotten.append((i-1, j))
                    affected = True
                if j+1 < len(grid[0]) and grid[i][j+1] == 1:
                    grid[i][j+1] = 2
                    new_rotten += 1
                    rotten.append((i, j+1))
                    affected = True
                if j-1 >= 0 and grid[i][j-1] == 1:
                    grid[i][j-1] = 2
                    new_rotten += 1
                    rotten.append((i, j-1))
                    affected = True
            if affected:
                time += 1
        
        if new_rotten != og_fresh:
            return -1
        else:
            return time