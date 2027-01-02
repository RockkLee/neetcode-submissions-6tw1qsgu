# 9,1,4,2,3,3,7
# l
#       r
from functools import cache
from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        lenn = len(nums)
        if lenn == 1:
            return 1

        @cache
        def dfs(l: int, r: int) -> int:
            if r == lenn:
                return 0
            # take it
            opt1 = 0
            if l == -1 or nums[l] < nums[r]:
                opt1 = dfs(r, r + 1) + 1
            # skip it
            # keep `l` as it is to sed if the next `r` makes a valid subsequence
            opt2 = dfs(l, r + 1)
            return max(opt1, opt2)

        return dfs(-1, 0)