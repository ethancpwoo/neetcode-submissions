class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        out, path = [], []
        candidates = sorted(candidates)
        def backtrack(i, cum_sum):
            nonlocal out, path
            if cum_sum == target:
                out.append(path.copy())
                return
            if cum_sum > target or i == len(candidates):
                return
            path.append(candidates[i])
            backtrack(i+1, cum_sum+candidates[i])
            path.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            backtrack(i+1, cum_sum)
        backtrack(0, 0)
        return out