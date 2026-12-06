# XYZ
# O, U, Z, O, D, Y, X, A, Z, V
# 0  1  2  3  4  5  6  7  8  9
#                         r
#                l
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res: str | None = None

        tcnt = 0 
        tdic: dict[str,int] = defaultdict(int)
        for c in t:
            if c not in tdic:
                tcnt += 1
            tdic[c] += 1
        tset = tdic.keys()

        cnt = 0
        dic: dict[str,int] = defaultdict(int)


        l = 0
        for r in range(len(s)):
            c = s[r]
            if c in tset:
                dic[c] += 1
                if dic[c] == tdic[c]:
                    cnt += 1
            
            while cnt == tcnt:
                if s[l] in dic and dic[s[l]] > 0:
                    if not res or r - l + 1 < len(res):
                        res = s[l:r+1]
                    dic[s[l]] -= 1
                    if dic[s[l]] < tdic[s[l]]:
                        cnt -= 1
                l += 1
        return res if res else ""
