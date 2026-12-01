# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # need to look at hint 5 for this
        # I needed help from AI to solve this. This was way too hard. I could not solve this at all. Not even intuition wise. I could not type out the code. 
        inord_map = {inorder[idx]:idx for idx in range(len(inorder))}
        idx = 0
        
        def dfs(pre_start, pre_end, in_start, in_end): 
            if pre_start == pre_end:
                return None
            root = TreeNode(preorder[pre_start])
            in_root_idx = inord_map[root.val]
            left_sub_size = in_root_idx - in_start
            root.left = dfs(pre_start + 1, pre_start+1+left_sub_size, in_start, in_root_idx) 
            root.right = dfs(pre_start+left_sub_size+1, pre_end, in_root_idx+1, in_end)
            return root

        return dfs(0, len(preorder), 0, len(inorder))
        