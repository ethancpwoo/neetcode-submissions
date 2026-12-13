class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        out = []

        def dfs(n_open, n_close, path):
            nonlocal out
            if n_open == n and n_close == n:
                out.append(path)
                return
            elif n_open > n_close and n_open < n:
                dfs(n_open+1, n_close, path + '(')
                dfs(n_open, n_close+1, path + ')')
            elif n_close == n_open:
                dfs(n_open+1, n_close, path + '(')
            else:
                dfs(n_open, n_close+1, path + ')')

        dfs(0, 0, '')
        return out
        