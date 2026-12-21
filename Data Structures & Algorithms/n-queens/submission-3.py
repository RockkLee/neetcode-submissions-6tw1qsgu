# x x x x
# x x o o
# x o x o
# x o o x

#     0  1  2  3
#  0  0  1  2  3
#  1  4  5  6  7
#  2  8  9 10 11
#  3 12 13 14 15
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        grid = [["." for _ in range(n)] for _ in range(n)]
        res: List[List[str]] = []
        size = n * n
        
        pos_diag: set[int] = set()  # row + col
        neg_diag: set[int] = set()  # row - col
        col_set: set[int] = set()
        row_set: set[int] = set()
        
        total = 0
        
        def dfs(row: int, col: int):
            nonlocal total
            # Base case:
            # placed all n queens -> save a copy of the board
            if total == n:
                res.append(["".join(r) for r in grid])
                return
            # Base case: ran past the last row
            if row == n:
                return
            # Base case:
            # every row should have one queen 
            # -> `row > total` means there is a row doesn't have a queen
            if row > total:
                return

            # Next cell in row-major order
            next_row, next_col = 0, 0
            if col == n - 1: 
                next_row, next_col = row + 1, 0
            else:
                next_row, next_col = row, col + 1


            # take it
            if (
                row - col not in neg_diag and
                row + col not in pos_diag and
                row not in row_set and
                col not in col_set
            ):
                total += 1
                grid[row][col] = "Q"
                neg_diag.add(row - col)
                pos_diag.add(row + col)
                row_set.add(row)
                col_set.add(col)

                # dfs(next_row, next_col)
                dfs(row + 1, 0)  # <-- Jump straight to next row

                total -= 1
                grid[row][col] = "."
                neg_diag.remove(row - col)
                pos_diag.remove(row + col)
                row_set.remove(row)
                col_set.remove(col)

            # not take it
            dfs(next_row, next_col)
        
        dfs(0, 0)
        return res