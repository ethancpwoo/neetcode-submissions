# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
    # do a bfs and encode if there is something, put n if not 
        q = deque([root])
        out = []
        while q:
            n = q.popleft()
            if n is None:
                out.append('n')
            else:
                q.append(n.left)
                q.append(n.right)
                out.append(f'{n.val}')
        return ','.join(out)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = data.split(',') 
        if tokens[0] == 'n': return None
        root = TreeNode(int(tokens[0]))
        q = deque([root])
        i = 1
        while q:
            n = q.popleft() 
            for side in ('left', 'right'):
                token = tokens[i] 
                if token != 'n':
                    node = TreeNode(int(token))
                    if side == 'left':
                        n.left = node
                    else: 
                        n.right = node
                    q.append(node)
                i += 1
        return root
        
