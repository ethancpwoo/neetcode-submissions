# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lca = None

        def dfs(root):
            nonlocal lca
            if root is None:
                return False
            left = dfs(root.left)
            right = dfs(root.right)
            if root.val >= p.val and root.val <= q.val:
                lca = root
                return True
            elif root.val <= p.val and root.val >= q.val:
                lca = root
                return True
            return False 

        dfs(root)
        return lca
        
        