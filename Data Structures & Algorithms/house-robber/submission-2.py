from functools import *

class Solution:
    def rob(self, nums: List[int]) -> int:
        lenn = len(nums)

        @cache
        def dfs(i: int) -> int:
            if i >= lenn:
                return 0
            
            # skip it
            opt1= dfs(i + 1) 
            # take it
            opt2 = dfs(i + 2) + nums[i]
            return max(opt1, opt2)
        
        return dfs(0)
