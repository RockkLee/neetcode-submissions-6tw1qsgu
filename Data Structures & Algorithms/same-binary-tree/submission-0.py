# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def preorder(p: TreeNode, q: TreeNode):
            if p and not q:
                return False
            if not p and q:
                return False
            if not p and not q:
                return True
            if p.val != q.val:
                return False
            lres = preorder(p.left, q.left)
            if lres == False:
                return False
            rres = preorder(p.right, q.right)
            if rres == False:
                return False
            return True
        return preorder(p, q)