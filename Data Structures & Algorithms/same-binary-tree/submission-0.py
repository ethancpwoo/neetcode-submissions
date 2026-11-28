# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        elif p is None and q:
            return False
        elif p and q is None:
            return False
        else:
            left_check = self.isSameTree(p.left, q.left)
            right_check = self.isSameTree(p.right, q.right)
            cur_check = p.val == q.val
            return (cur_check and left_check and right_check)