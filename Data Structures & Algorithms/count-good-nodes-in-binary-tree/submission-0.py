# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        total = 0
        def dfs(root, max_val):
            nonlocal total
            if root is None:
                return 0 
            if root.val >= max_val:
                max_val = root.val 
                total += 1
            dfs(root.left, max_val)
            dfs(root.right, max_val)
            return root.val  
        dfs(root, root.val)
        return total