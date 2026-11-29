# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # is this not just bfs? 
        if root is None:
            return []
        d = deque([root])
        res = []

        while d: 
            children = d.copy()
            d = deque([])
            ls = []
            while children:
                n = children.popleft()
                ls.append(n.val)
                if n.left:
                    d.append(n.left)
                if n.right:
                    d.append(n.right)
            res.append(ls)
        
        return res

