class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # how would you even go about this...
        # so you can an int as an input. 
        # lets see if we can draw out a few cases first. 
        # the intuition is that we iterate across the first row
        # place a queen and find the next queen that we can put down that isnt blocked.
        # repeat until reach queen
        # that was not it
        # dfs? So iterate over one row, the intuition is that it cannot be in the same 
        # row or column or diag. so... 
        board = [['.' for x in range(n)] for x in range(n)]
        cols, pos_diag, neg_diag = set(), set(), set()
        out = []
        
        def dfs(row): 
            if row == n:
                word_board = ["".join(r) for r in board]
                out.append(word_board.copy())
                return
            for col in range(n):
                if col in cols or (row+col) in pos_diag or (row-col) in neg_diag:
                    continue
                cols.add(col)
                pos_diag.add(row+col)
                neg_diag.add(row-col)

                board[row][col] = 'Q'

                dfs(row+1)

                cols.remove(col)
                pos_diag.remove(row+col)
                neg_diag.remove(row-col)
                
                board[row][col] = '.'
        
        dfs(0)
        return out
                    