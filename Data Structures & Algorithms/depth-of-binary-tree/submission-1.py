# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        maxx = 0
        
        
        def inorder(node: TreeNode, depth: int) -> int:
            if not node:
                return depth
            ldepth = inorder(node.left, depth + 1)
            rdepth = inorder(node.right, depth + 1)
            return max(ldepth, rdepth)

        return inorder(root, 0)
