# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        q = deque([root])
        res = [] 
        while q:
            rightSide = None
            qLen = len(q)
            for i in range(qLen):
                n = q.popleft()
                if n:
                    rightSide = n
                    q.append(n.left)
                    q.append(n.right)
            if rightSide:
                res.append(rightSide.val)
        return res