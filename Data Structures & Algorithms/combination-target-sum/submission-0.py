class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out= []
        path = []
        def backtrack(i, cum_sum):
            nonlocal out, path
            if cum_sum == target:
                out.append(path.copy())
                return
            if i == len(nums) or cum_sum > target: 
                return
            path.append(nums[i])
            backtrack(i, cum_sum+nums[i])
            path.pop()
            backtrack(i+1, cum_sum)
        backtrack(0, 0) 
        return out 