class Solution:
    def countSubstrings(self, s: str) -> int:
        lenn = len(s)

        def expand(l: int, r:int) -> int:
            cnt = 0
            while l >= 0 and r < lenn and s[l] == s[r]:
                l -= 1
                r += 1
                cnt += 1
            return cnt
        
        res = 0
        for i in range(len(s)):
            # odd
            cnt = expand(i, i)
            res += cnt
            # print(f"i:{i}, o_l: {o_l}, o_r: {o_r}")
            # even
            cnt = expand(i, i + 1)
            res += cnt
            # print(f"i:{i}, e_l: {e_l}, e_r: {e_r}")
        return res
        