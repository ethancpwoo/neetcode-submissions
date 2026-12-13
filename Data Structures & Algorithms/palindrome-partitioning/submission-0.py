class Solution:
    def partition(self, s: str) -> List[List[str]]:
        out = []
        path = []
        def check_palin(s):
            if not s:
                return False
            l, r = 0, len(s)-1
            res = True
            while l < r:
                if s[l] != s[r]:
                    res = False
                    break
                l += 1
                r -= 1
            return res
    
        def dfs(k):
            nonlocal out, path
            if k == len(s): 
                out.append(path.copy())
                return
            for j in range(k, len(s)):
                if check_palin(s[k:j+1]):
                    path.append(s[k:j+1])
                    dfs(j+1)
                    path.pop()

        dfs(0)

        return out