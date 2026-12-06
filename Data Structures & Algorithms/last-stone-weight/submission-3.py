class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        hq = [-s for s in stones]
        heapq.heapify(hq)

        # print(f"hq:{hq}")
        res = heapq.heappop(hq)
        while hq:
            # print(f"B -> res:{res}, hq:{hq}")
            tmp = heapq.heappop(hq)
            res = -res - (-tmp)
            if res > 0:
                heapq.heappush(hq, -res)
            if hq:
                res = heapq.heappop(hq)
            # print(f"A -> res:{res}, hq:{hq}")

        return -res
