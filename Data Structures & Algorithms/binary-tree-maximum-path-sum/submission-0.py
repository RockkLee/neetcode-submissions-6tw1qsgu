# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxx = -1001

        def postorder(node: TreeNode | None) -> int:
            nonlocal maxx
            if not node:
                return -1001
            lres = postorder(node.left)
            rres = postorder(node.right)
            local_max = max(node.val, lres + node.val, rres + node.val)
            maxx = max(maxx, local_max, lres + rres + node.val)
            return local_max
        
        postorder(root)
        return maxx