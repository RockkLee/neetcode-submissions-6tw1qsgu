from collections import *
from heapq import *

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        neighbors: dict[int, list[tuple[int,int]]] = defaultdict(list)
        for ls in times:
            src, dst, time = ls[0], ls[1], ls[2]
            neighbors[src].append((time, dst))
        
        res = 0
        seen: set[int] = set()
        minhp = [(0, k)]
        while minhp:
            time, node = heappop(minhp)
            # Cannot return here 
            # since there could be a stale element in `minhp` before the actual unvisited elements
            if node in seen:
                continue
            seen.add(node)
            res = time
            for t, nei in neighbors[node]:
                if nei not in seen:
                    heappush(minhp, (time + t, nei))
        return -1 if len(seen) != n else res

