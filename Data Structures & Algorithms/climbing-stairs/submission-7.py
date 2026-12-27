from functools import cache

class Solution:
    def climbStairs(self, n: int) -> int:
        
        @cache
        def dfs(i: int) -> int:
            if i >= n:
                if i == n:
                    return 1
                return 0
            return dfs(i + 1) + dfs(i + 2)
        
        return dfs(0)