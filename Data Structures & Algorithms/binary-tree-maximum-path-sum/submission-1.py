# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # lets try a brute force first, i cant even implement the brute force.
        # so for each node, go to another node. But how do I even go about a "go to" node function 
        # do I have to do a dfs for each ?
        # i watched the neetcode video, but didnt watch the implementation. 
        # The intuition is to do dfs, see if there is a split check if the recursive split is better or if the returned path is bigger
        max_num = float('-inf')
        def dfs(root):
            nonlocal max_num
            if root is None:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            split_val = root.val + left + right
            max_num = max(split_val, max_num)
            path = root.val + max(left, right, 0)
            max_num = max(path, max_num)
            return path
        dfs(root) 
        return max_num 



        