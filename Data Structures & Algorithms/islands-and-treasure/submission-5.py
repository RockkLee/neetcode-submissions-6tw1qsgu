class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return

        INF = 2147483647
        rlen, clen = len(grid), len(grid[0])
        dq: deque[tuple[int, int]] = deque()

        for r in range(rlen):
            for c in range(clen):
                if grid[r][c] == 0:
                    dq.append((r, c))

        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        while dq:
            row, col = dq.popleft()
            val = grid[row][col]
            for dr, dc in directions:
                r, c = row + dr, col + dc
                if 0 <= r < rlen and 0 <= c < clen and grid[r][c] == INF:
                    grid[r][c] = val + 1
                    dq.append((r,c))

