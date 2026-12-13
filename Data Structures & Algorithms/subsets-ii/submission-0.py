class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        out, path = [], []
        nums = sorted(nums)

        def backtrack(i):
            nonlocal out, path
            if i == len(nums):
                out.append(path.copy())
                return
            path.append(nums[i])
            backtrack(i+1)
            num = path.pop()
            if path and num == path[-1]:
                return
            backtrack(i+1)
            
        backtrack(0)
        return out