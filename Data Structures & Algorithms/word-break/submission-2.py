from functools import cache
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        lenn = len(s)
        sett: set[str] = set()
        for w in wordDict:
            sett.add(w)
        print(f"lenn:{lenn}, sett:{sett}")

        @cache
        def dfs(l: int) -> bool:
            print(f"l:{l}")
            if l >= lenn:
                # print(f"hit >> l:{l}")
                return True
            for r in range(l, lenn):
                if s[l:r+1] in sett:
                    # print(f"w:{s[l:r+1]}, l:{l}, r:{r}")
                    if dfs(r + 1) == True:
                        return True
            # print(f"miss >> l:{l}")
            return False

        return dfs(0)
