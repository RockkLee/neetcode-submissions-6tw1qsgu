class Solution:
    def longestPalindrome(self, s: str) -> str:
        lenn = len(s)
        best_l, best_r = 0 ,0

        def expand(l: int, r:int) -> tuple[int,int]:
            ll, rr = l , l
            while l >= 0 and r < lenn and s[l] == s[r]:
                ll, rr = l, r
                l -= 1
                r += 1
            return (ll, rr)
        
        for i in range(lenn):
            # odd
            o_l, o_r = expand(i, i)
            if o_r - o_l > best_r - best_l:
                best_l, best_r = o_l, o_r
            # even
            e_l, e_r = expand(i, i + 1)
            if e_r - e_l > best_r - best_l:
                best_l, best_r = e_l, e_r
        return s[best_l:best_r+1]

            
            
        