"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        # k: origin, v: clone
        clones: dict[Node, Node] = {}

        def dfs(cur: Node) -> Node:
            if cur in clones:
                return clones[cur]
            clones[cur] = Node(val=cur.val)
            for nei in cur.neighbors:
                copied = dfs(nei)
                clones[cur].neighbors.append(copied)
            return clones[cur]

        return dfs(node)
