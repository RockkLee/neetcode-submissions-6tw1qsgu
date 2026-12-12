class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rlen, clen = len(grid), len(grid[0])
        dq: deque[tuple[int,int]] = deque()
 
        def bfs(row: int, col: int):
            dq.append((row, col))
            while dq:
                r, c = dq.popleft()
                if grid[r][c] != "1":
                    continue
                grid[r][c] = "2"
                if 0 <= r - 1 and grid[r-1][c] == "1":
                    dq.append((r - 1, c))
                if r + 1 < rlen and grid[r+1][c] == "1":
                    dq.append((r + 1, c))
                if 0 <= c - 1 and grid[r][c-1] == "1":
                    dq.append((r, c - 1))
                if c + 1 < clen and grid[r][c+1] == "1":
                    dq.append((r, c + 1))

        total = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    total += 1
                    bfs(r, c)
        return total
