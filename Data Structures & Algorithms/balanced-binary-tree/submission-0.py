# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# leetcode 110
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def postorder(node: TreeNode) -> int:
            if not node:
                return 0
            lheight = postorder(node.left)
            if lheight == -1:
                return -1
            rheight = postorder(node.right)
            if rheight == -1:
                return -1
            if abs(lheight - rheight) > 1:
                return -1
            return max(lheight, rheight) + 1
        
        return postorder(root) != -1