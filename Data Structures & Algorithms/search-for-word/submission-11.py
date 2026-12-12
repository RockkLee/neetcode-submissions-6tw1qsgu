# board=[
# ["A","B","C","E"],
# ["S","F","C","S"],
# ["A","D","E","E"]
#]
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        wlen = len(word)
        nlen, mlen = len(board), len(board[0])
        seen: set[tuple[int,int]] = set()

        def dfs(i: int, n: int, m: int) -> bool:
            if (not 0 <= n < nlen) or (not 0 <= m < mlen):
                return False
            if (n, m) in seen:
                return False
            if word[i] != board[n][m]:
                return False
            if i == wlen - 1:
                return True

            seen.add((n, m))
            if dfs(i + 1, n+1, m):
                return True
            if dfs(i + 1, n-1, m):
                return True
            if  dfs(i + 1, n, m+1):
                return True
            if  dfs(i + 1, n, m-1):
                return True
            seen.remove((n, m))
            return False
        
        for n in range(nlen):
            for m in range(mlen):
                c = board[n][m]
                if c == word[0] and dfs(0, n, m):
                    return True
        return False
