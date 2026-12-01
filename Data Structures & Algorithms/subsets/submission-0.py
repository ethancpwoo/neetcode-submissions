class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # all possible subsets...
        # how can we do this? So do we iterate throuhg the array, where each element has to include the one before it? 
        # this a backtracking question..
        res = []
        path = []
        def backtrack(i):
            nonlocal res, path
            if len(nums) == i:
                res.append(path.copy())
                return
            backtrack(i+1)
            path.append(nums[i])
            backtrack(i+1) 
            path.pop()
        backtrack(0)
        return res

