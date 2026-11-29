# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def chk_subtree(p: TreeNode, q: TreeNode) -> bool:
            if p and not q:
                return False
            if not p and q:
                return False
            if not p and not q:
                return True
            if p.val != q.val:
                return False
            lres = chk_subtree(p.left, q.left)
            rres = chk_subtree(p.right, q.right)
            return lres and rres
        
        def preorder(node: TreeNode) -> bool:
            if not node:
                return False
            if node.val == subRoot.val:
                if chk_subtree(node, subRoot):
                    return True
            lres = preorder(node.left)
            rres = preorder(node.right)
            return lres or rres

        return preorder(root)