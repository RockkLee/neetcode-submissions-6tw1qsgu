from functools import *

class Solution:
    def rob(self, nums: List[int]) -> int:
        lenn = len(nums)
        if lenn == 1:
            return nums[0]
        if lenn == 2:
            return max(nums)

        @cache
        def dfs(i: int, n: int) -> int:
            if i >= n:
                return 0
            # skip it
            opt1 = dfs(i + 1, n)
            # take it
            opt2 = dfs(i + 2, n) + nums[i]
            return max(opt1, opt2)
        
        return max(dfs(0, lenn - 1), dfs(1, lenn))
