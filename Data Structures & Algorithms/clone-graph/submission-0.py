"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        m = {}
        m[node] = Node(node.val)
        og_neighbors = deque([node])

        while og_neighbors:
            n_cur = og_neighbors.popleft()
            for n in n_cur.neighbors:
                if n not in m:
                    m[n] = Node(n.val)
                    og_neighbors.append(n)
                m[n_cur].neighbors.append(m[n])

        return m[node]