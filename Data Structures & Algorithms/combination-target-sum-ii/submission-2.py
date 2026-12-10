# 1, 2, 2, 4, 5, 6, 9
#i=0                             []
#i=1               [1]                        []
#i=2       [1,2]          [1]
#i=3  [1,2,2]  [1,2]  [1,2]  [1]
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        summ = 0
        path: List[int] = []
        res: List[List[int]] = []
        candidates.sort()
        lenn = len(candidates)

        def dfs(i: int):
            nonlocal summ
            if i >= lenn or summ >= target:
                if summ == target:
                    res.append(path[:])
                return
            # take it
            summ += candidates[i]
            path.append(candidates[i])
            dfs(i+1)
            summ -= path.pop()
            # skip it
            while i < lenn - 1 and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i+1)

        dfs(0)
        return res