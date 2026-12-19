class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Each node starts as its own parent (n isolated components).
        # Example (n = 4): parent = [0, 1, 2, 3], size = [1, 1, 1, 1]
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            # Return the root (boss) of the component containing x.
            # A node is a root if and only if parent[x] == x.
            if parent[x] != x:
                # Path compression: point x directly to its root.
                # Flattening the tree keeps future lookups nearly O(1).
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> bool:
            # Find the current roots for both endpoints.
            ra, rb = find(a), find(b)

            # Same root means already connected; skip redundant edge.
            if ra == rb:
                return False

            # Union by size: attach the smaller tree under the larger.
            if size[ra] < size[rb]:
                ra, rb = rb, ra

            # Merge rb's tree under ra and update ra's component size.
            parent[rb] = ra
            size[ra] += size[rb]
            return True

        # Start with n separate components.
        components = n
        for u, v in edges:
            # Each successful merge reduces the component count by 1.
            if union(u, v):
                components -= 1

        return components