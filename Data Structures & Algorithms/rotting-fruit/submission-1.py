class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rlen, clen = len(grid), len(grid[0])
        dq: deque[tuple[int,int]] = deque()
        dirs = ((1,0), (-1,0), (0,1), (0,-1))

        for r in range(rlen):
            for c in range(clen):
                if grid[r][c] == 2:
                    dq.append((r,c))
        
        while dq:
            row, col = dq.popleft()
            for dr, dc in dirs:
                nxt_r, nxt_c = row + dr, col + dc
                if 0 <= nxt_r < rlen and 0 <= nxt_c < clen and grid[nxt_r][nxt_c] == 1: 
                    grid[nxt_r][nxt_c] = grid[row][col] + 1
                    dq.append((nxt_r, nxt_c))
        
        maxx = 2
        for r in range(rlen):
            for c in range(clen):
                val = grid[r][c]
                if val == 1:
                    return -1
                maxx = max(maxx, val)
        return maxx - 2