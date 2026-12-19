class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        neighbors: dict[int,list[int]] = defaultdict(list)
        for e in edges:
            neighbors[e[0]].append(e[1])
            neighbors[e[1]].append(e[0])
        seen: set[int] = set()

        def bfs(i: int):
            dq: deque[int] = deque()
            dq.append(i)
            while dq:
                node = dq.popleft()
                seen.add(node)
                for nei in neighbors[node]:
                    if nei not in seen:
                        dq.append(nei)
        cnt = 0
        for i in range(n):
            if i not in seen:
                bfs(i)
                cnt += 1
        return cnt

