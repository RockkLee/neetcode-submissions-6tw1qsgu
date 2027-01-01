from functools import cache


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        print(coins)

        @cache
        def dfs(amt: int) -> int | float:
            if amt == 0:
                return 0
            res = float('inf')
            for c in coins:
                # print(f"bef >> amt:{amt},  c:{c}")
                nxt_amt = amt - c
                if nxt_amt < 0:
                    continue
                # print(f"nxt_amt: {nxt_amt}")
                opt = dfs(nxt_amt) + 1
                # print(f"aft >> amt:{amt},  c:{c}, opt:{opt}")
                res = min(res, opt)
            return res
        
        ans = dfs(amount)
        return -1 if ans >= float('inf') else int(ans)

