# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxx = 0

        def postorder(node: TreeNode):
            nonlocal maxx
            if not node:
                return 0
            lheight = postorder(node.left)
            rheight = postorder(node.right)
            maxx = max(maxx, lheight + rheight)
            return max(lheight, rheight) + 1
        
        postorder(root)
        return maxx