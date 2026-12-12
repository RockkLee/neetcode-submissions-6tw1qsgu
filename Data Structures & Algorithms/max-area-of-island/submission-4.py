class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rlen, clen = len(grid), len(grid[0])
        dq: deque[tuple[int,int]] = deque()
 
        def bfs(row: int, col: int) -> int:
            dq.append((row, col))
            area = 0
            while dq:
                r, c = dq.popleft()
                if grid[r][c] != 1:
                    continue
                area += 1
                grid[r][c] = 2
                if 0 <= r - 1 and grid[r-1][c] == 1:
                    dq.append((r - 1, c))
                if r + 1 < rlen and grid[r+1][c] == 1:
                    dq.append((r + 1, c))
                if 0 <= c - 1 and grid[r][c-1] == 1:
                    dq.append((r, c - 1))
                if c + 1 < clen and grid[r][c+1] == 1:
                    dq.append((r, c + 1))
            return area

        maxx = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    maxx = max(maxx, bfs(r, c))
        return maxx
