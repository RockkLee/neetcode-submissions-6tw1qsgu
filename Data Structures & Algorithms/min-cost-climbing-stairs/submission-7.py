from functools import *

class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        lenn = len(cost)

        @cache
        def dfs(i: int) -> int:
            if i >= lenn:
                return 0
            return min(dfs(i + 1), dfs(i + 2)) + cost[i]

        return min(dfs(0), dfs(1))