class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(i, j, k):
            if k == len(word):
                return True
            if i < 0 or j < 0 or i >= len(board) or j >= len(board[0]) or board[i][j] == '#' or word[k] != board[i][j]:
                return False

            board[i][j] = '#'
            res = (
                dfs(i-1, j, k+1) or
                dfs(i+1, j, k+1) or
                dfs(i, j+1, k+1) or
                dfs(i, j-1, k+1)
            )
            board[i][j] = word[k]
            return res

        for r_idx in range(len(board)):
            for c_idx in range(len(board[0])):
                if board[r_idx][c_idx] == word[0]:
                    res = dfs(r_idx, c_idx, 0)
                    if res:
                        return True
        return False
            