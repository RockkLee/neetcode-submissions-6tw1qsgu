from heapq import *
from collections import *

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        neis: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for s, d, c in flights:
            neis[s].append((c, d))
        
        seen: dict[int, int] = dict() # node, steps
        minhp = [(0, src, -1)] # cost, node, num of steps
        while minhp:
            cost, node, steps = heappop(minhp)
            if node == dst:
                return cost
            if steps >= k:
                continue
            if node in seen and steps >= seen[node]:
                continue
            seen[node] = steps
            for c, nei in neis[node]:
                if nei not in seen or steps + 1 < seen[nei]:
                    heappush(minhp, (cost + c, nei, steps + 1))
        return -1
                

