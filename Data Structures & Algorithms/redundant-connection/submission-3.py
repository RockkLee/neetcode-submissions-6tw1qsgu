class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        seen = [False] * (n + 1)
        cycle = set()
        cycleStart = -1

        # Returns True once the cycle is found, triggering stack unwinding.
        # While unwinding back to cycleStart, each node adds itself to `cycle`; 
        # resetting cycleStart to -1 excludes outside ancestors.
        def dfs(node: int, pre: int) -> bool:
            nonlocal cycleStart
            if seen[node]:
                # Hit a visited node: mark where the cycle starts.
                cycleStart = node
                return True

            seen[node] = True
            for nei in adj[node]:
                if nei == pre:
                    continue
                if dfs(nei, node):
                    if cycleStart != -1:
                        cycle.add(node)
                    if node == cycleStart:
                        # Back at cycle entry; stop recording ancestors.
                        cycleStart = -1
                    return True
            return False

        dfs(1, -1)

        # Iterate over the input edges in reverse to get the "last" edge 
        for u, v in reversed(edges):
            if u in cycle and v in cycle:
                return [u, v]

        return []