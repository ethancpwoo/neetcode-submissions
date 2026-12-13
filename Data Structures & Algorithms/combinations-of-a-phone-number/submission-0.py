class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        num_to_char = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz', 
        } 
        out = []
        path = ''
        def dfs(k): 
            nonlocal out, path
            if k == len(digits):
                out.append(path)
                return
            keys = num_to_char[digits[k]]
            for char in keys:
                path += char
                dfs(k+1)
                path = path[:-1]
        dfs(0)
        return out
            
                

            


            

