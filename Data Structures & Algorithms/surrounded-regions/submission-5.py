class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rlen, clen = len(board), len(board[0])
        seen: set[tuple[int,int]] = set() 
        
        def bfs(row: int, col: int):
            dq: deque[tuple[int,int]] = deque()
            dq.append((row,col))
            seen.add((row,col))
            
            tups, is_valid = [], True
            dirs = [(1,0), (-1,0), (0,1), (0,-1)]
            while dq:
                r, c = dq.popleft()
                tups.append((r, c))
                for dr, dc in dirs:
                    rr, cc = r + dr, c + dc
                    if not (
                        0 <= rr < rlen and
                        0 <= cc < clen
                    ):
                        is_valid = False
                        continue
                    if (rr, cc) not in seen and board[rr][cc] == "O":
                        dq.append((rr,cc))
                        seen.add((rr,cc))
            if is_valid:
                for r, c in tups:
                    board[r][c] = "X"
        
        for r in range(rlen):
            for c in range(clen):
                if (
                    (r,c) not in seen and
                    board[r][c] == "O" and
                    0 < r < rlen - 1 and
                    0 < c < clen - 1
                ):
                    bfs(r, c)
                
