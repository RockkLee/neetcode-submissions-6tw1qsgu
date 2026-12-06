# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        res: list[str] = []
        def preorder(node: TreeNode | None):
            if not node:
                res.append("N")
                return
            res.append(str(node.val))
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        return ",".join(res)


    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        ls = data.split(",")
        i = 0
        def preorder() -> TreeNode | None:
            nonlocal i
            if ls[i] == "N":
                i += 1
                return None
            node = TreeNode(val=int(ls[i]))
            i += 1
            node.left = preorder()
            node.right = preorder()
            return node
        return preorder()