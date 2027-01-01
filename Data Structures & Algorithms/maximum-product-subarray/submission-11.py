from functools import cache


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        maxx = minn = 1
        for n in nums:
            cur_max = max(maxx * n, minn * n, n)
            cur_min = min(maxx * n, minn * n, n)
            maxx, minn = cur_max, cur_min
            res = max(res, maxx)
            # print(f"n:{n}, maxx:{maxx}, minn:{minn}, res:{res}")
        return res

