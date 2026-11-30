# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # in order traversal
        
        def dfs(root, low, hi):
            if root is None:
                return True
            left = dfs(root.left, low, root.val)
            if root.val >= hi: 
                return False
            right = dfs(root.right, root.val, hi)
            if root.val <= low:
                return False
            return left and right
            
        return dfs(root, float('-inf'), float('inf'))
