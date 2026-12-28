from functools import cache

class Solution:
    def numDecodings(self, s: str) -> int:
        lenn = len(s)

        @cache
        def dfs(i: int) -> int:
            if i >= lenn:
                if i == lenn:
                    return 1
                return 0

            # get 2 digits
            opt1 = 0
            if i < lenn - 1 and 1 <= int(s[i]) <= 2 and 0 <= int(s[i:i+2]) <= 26:
                opt1 += dfs(i + 2)
            # get 1 digit
            opt2 = 0
            if 1 <= int(s[i]) <= 9:
                opt2 = dfs(i + 1)
            return opt1 + opt2
        
        return dfs(0)

