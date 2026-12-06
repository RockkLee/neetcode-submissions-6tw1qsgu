class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hq = []
        for x, y in points:
            hq.append([(x**2) + (y**2), x, y])
        heapq.heapify(hq) # O(n)

        res = []
        while k > 0: # O(k * logn)
            dist, x, y = heapq.heappop(hq)
            res.append([x, y])
            k -= 1
        return res
