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
            
            dfs(i+1)
            path.append(nums[i])
            dfs(i+1)
            path.pop()
        
        dfs(0)
        return res
