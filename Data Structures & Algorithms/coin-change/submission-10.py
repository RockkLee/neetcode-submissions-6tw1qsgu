from functools import cache


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        @cache
        def dfs(amt: int) -> int | float:
            if amt == 0:
                return 0
            res = float('inf')
            for c in coins:
                nxt_amt = amt - c
                if nxt_amt < 0:
                    continue
                opt = dfs(nxt_amt) + 1
                res = min(res, opt)
            return res
        
        ans = dfs(amount)
        return -1 if ans >= 1e91 else int(ans)

