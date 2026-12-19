class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        visited = set()
        def dfs(i, j):
            if i < 0 or j < 0 or i >= len(board) or j >= len(board[0]) or (i,j) in visited or  board[i][j] == 'X':
                return 
            visited.add((i,j)) 
            down = dfs(i+1, j)
            up = dfs(i-1, j)
            right = dfs(i, j+1)
            left = dfs(i, j-1)


        o_ls = []
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == 'O':
                    o_ls.append((row, col))
        
        for row in range(len(board)):
            dfs(row, 0)
            dfs(row, len(board[0])-1)
        for col in range(len(board[0])):
            dfs(0, col)
            dfs(len(board)-1, col) 
        
        for o in o_ls: 
            if o not in visited: 
                board[o[0]][o[1]] = 'X'