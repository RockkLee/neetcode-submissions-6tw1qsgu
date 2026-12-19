class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        neighbors: dict[int,list[int]] = defaultdict(list)
        for e in edges:
            neighbors[e[0]].append(e[1])
            neighbors[e[1]].append(e[0])
        
        seen: set[int] = set()

        def dfs(i: int, pre: int):
            if i in seen:
                return False
            seen.add(i)
            for nei in neighbors[i]:
                if nei != pre:
                    if not dfs(nei, i):
                        return False
            return True

        if not dfs(0, -1):
            return False
        return True if len(seen) == n else False
