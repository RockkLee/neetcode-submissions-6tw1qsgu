# 4 2 7 3 4
# 7 4 6 4 7
# 6 3 5 3 6
#
# 1 1 0 0 0
# 1 0 0 0 0
# 0 0 0 0 0
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rlen, clen = len(heights), len(heights[0])
        grid_pac = [[0 for _ in range(clen)] for _ in range(rlen)]
        grid_atl = [[0 for _ in range(clen)] for _ in range(rlen)]

        dq_pac: deque[tuple[int, int]] = deque()
        dq_atl: deque[tuple[int, int]] = deque()
        seen_pac: set[tuple[int, int]] = set()
        seen_atl: set[tuple[int, int]] = set()
        for c in range(clen):
            dq_pac.append((0, c))
            seen_pac.add((0, c))
        for r in range(1, rlen):
            dq_pac.append((r, 0))
            seen_pac.add((r, 0))
        for c in range(clen):
            dq_atl.append((rlen - 1, c))
            seen_atl.add((rlen - 1, c))
        for r in range(rlen):
            dq_atl.append((r, clen - 1))
            seen_atl.add((r, clen - 1))

        def bfs(dq: deque[tuple[int, int]], seen: set[tuple[int, int]], grid: List[List[int]]):
            dirs = {(1, 0), (-1, 0), (0, 1), (0, -1)}
            while dq:
                row, col = dq.pop()
                grid[row][col] = 1
                for dr, dc in dirs:
                    r, c = row + dr, col + dc
                    if (
                        (r, c) not in seen and
                        0 <= r < rlen and 
                        0 <= c < clen and
                        heights[r][c] >= heights[row][col]
                    ):
                        dq.append((r, c))
                        seen.add((r, c))

        bfs(dq_pac, seen_pac, grid_pac)
        bfs(dq_atl, seen_atl, grid_atl)
        print(grid_pac)
        print(grid_atl)

        res = []
        for r in range(rlen):
            for c in range(clen):
                if grid_pac[r][c] * grid_atl[r][c] > 0:
                    res.append([r, c])
        return res
