from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # def find_edges(r, c):
        #     pacific = False
        #     atlantic = False
        #     q = deque([(r,c)])
        #     
        #     while q:
        #         i, j = q.popleft()
        #         if i-1 >= 0:
        #             if heights[i-1][j] <= height[i][j]:
        #                 q.append((i-1, j)) 
        #         else:
        #             pacific = True
        #         if j-1 >= 0:
        #             if heights[i][j-1] <= height[i][j]:
        #                 q.append((i, j-1)) 
        #         else:
        #             pacific = True
        #         if i+1 < len(heights):
        #             if heights[i+1][j] <= height[i][j]:
        #                 q.append((i+1, j)) 
        #         else:
        #             atlantic = True
        #         if j+1 < len(heights[0]):
        #             if heights[i][j+1] <= height[i][j]:
        #                 q.append((i, j+1)) 
        #         else:
        #             atlantic = True
        #         if atlantic and pacific:
        #             return True
        #     return False
        #         
        # for row in range(len(heights)):
        #     for col in range(len(heights[0])):
        #         # find if it can reach the edge
        # brute force bfs solution.. 
        pacific = set()
        def pacific_dfs(i, j, max_val):
            if i < 0 or j < 0 or i >= len(heights) or j >= len(heights[0]) or heights[i][j] < max_val or (i,j) in pacific:
                return
            pacific.add((i,j))
            pacific_dfs(i+1, j, max(max_val, heights[i][j]))
            pacific_dfs(i-1, j, max(max_val, heights[i][j]))
            pacific_dfs(i, j+1, max(max_val, heights[i][j]))
            pacific_dfs(i, j-1, max(max_val, heights[i][j]))

        # pacific edge is [row][0] and [0][col]
        for row in range(len(heights)):
            pacific_dfs(row, 0, heights[row][0]) 
        for col in range(len(heights[0])):
            pacific_dfs(0, col, heights[0][col]) 

        atlantic = set()
        def atlantic_dfs(i, j, max_val):
            if i < 0 or j < 0 or i >= len(heights) or j >= len(heights[0]) or heights[i][j] < max_val or (i,j) in atlantic:
                return
            atlantic.add((i,j))
            atlantic_dfs(i+1, j, max(max_val, heights[i][j]))
            atlantic_dfs(i-1, j, max(max_val, heights[i][j]))
            atlantic_dfs(i, j+1, max(max_val, heights[i][j]))
            atlantic_dfs(i, j-1, max(max_val, heights[i][j]))

        #atlantic edge is [row][-1] and [-1][col]
        for row in range(len(heights)):
            atlantic_dfs(row, len(heights[0])-1, heights[row][-1]) 
        for col in range(len(heights[0])):
            atlantic_dfs(len(heights)-1, col, heights[-1][col]) 

        out = []
        for entry in atlantic:
            if entry in pacific:
                out.append([entry[0], entry[1]])
        
        return out