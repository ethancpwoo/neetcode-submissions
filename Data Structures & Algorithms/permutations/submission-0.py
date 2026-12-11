class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out = []
        path = []
        length_nums = len(nums)
        # Lets think about it, so for [1, 2, 3], what are the permutations? 
        # theres the case that 1 is in front so: [1, 2, 3], [1, 3, 2] done.
        # theres the case that 2 is in front so: [2, 1, 3], [2, 3, 1] done.
        # theres the case that 3 is in front so: [3, 1, 2], [3, 2, 1] done. 
        # so what are the cases we can recurse? 
        # once we take 1, the option can be 2 or 3.
        # once we take 2, the option can be 1 or 3. 

        # Lets generalize to 1, 2, 3, 4, 5
        # 1: [1, 2, 3, 4, 5], [1, 2, 3, 5, 4], [1, 2, 4, 3, 5], [1, 2, 4, 5, 3]
        # so the pattern im seeing is that we can traverse to the end, swap or not
        # these are my two branches, either take the current, or take the next

        def backtrack(remaining, path):
            nonlocal out
            if len(path) == length_nums:
                out.append(path)
                return 
            for num in remaining.keys(): 
                new_rm = remaining.copy()
                new_rm.pop(num)
                new_path = path.copy()
                new_path.append(num)
                backtrack(new_rm, new_path)

        dict_nums = {num:1 for num in nums}
        backtrack(dict_nums, [])
        return out  