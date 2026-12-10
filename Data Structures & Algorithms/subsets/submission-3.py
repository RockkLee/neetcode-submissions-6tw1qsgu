#         []
#     [1]     []
# [1,2]  [1]
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        lenn = len(nums)
        path, res = [], []

        def dfs(i: int):
            if i >= lenn:
                res.append(path[:])
                return
            # take it
            path.append(nums[i])
            dfs(i+1)
            path.pop()
            # skip it
            dfs(i+1)
        
        dfs(0)
        return res
