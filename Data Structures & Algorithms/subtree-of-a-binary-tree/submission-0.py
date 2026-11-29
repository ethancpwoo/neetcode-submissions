# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def equal_tree(p, q):
            if p is None and q is None:
                return True
            elif p is None and q:
                return False
            elif p and q is None:
                return False
            else:
                left_check = equal_tree(p.left, q.left)
                right_check = equal_tree(p.right, q.right)
                cur_check = p.val == q.val
                return (cur_check and left_check and right_check)

        if root is None:
            return False

        check_left = self.isSubtree(root.left, subRoot)
        check_right = self.isSubtree(root.right, subRoot)
        return check_left or check_right or equal_tree(root, subRoot)
