from collections import *
from heapq import *

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        lenn = len(points)
        neighbors: dict[int,list[tuple[int,tuple[int,int]]]] =  defaultdict(list)
        for i in range(lenn):
            xi, yi = points[i]
            for j in range(i + 1, lenn):
                xj, yj = points[j]
                dist = abs(xi - xj) + abs(yi - yj)
                neighbors[(xi, yi)].append((dist, (xj, yj)))
                neighbors[(xj, yj)].append((dist, (xi, yi)))
        
        res = 0
        seen: set[i] = set()
        minhp = [(0, (points[0][0], points[0][1]))]
        while minhp:
            dist, node = heappop(minhp)
            if node in seen:
                continue
            seen.add(node)
            res += dist
            xnode, ynode = node[0], node[1]
            for _, nei in neighbors[node]:
                if nei not in seen:
                    xnei, ynei = nei[0], nei[1]
                    d = abs(xnode - xnei) + abs(ynode - ynei) 
                    heappush(minhp, (d, (nei)))
        return res


            