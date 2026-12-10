#          []
#       [2]
#   [2,2]  [2,3]
# [2]
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        path, res = [], []
        lenn = len(nums)
        summ = 0

        def dfs(i: int):
            nonlocal summ
            if i >= lenn or summ >= target:
                if summ == target:
                    res.append(path[:])
                return
            summ += nums[i]
            path.append(nums[i])
            dfs(i)
            summ -= path.pop()
            dfs(i + 1)

        dfs(0)
        return res