# leetcode 42
# [0, 2, 0, 3, 1, 0, 1, 3, 2, 1]
# [0, 0, 2, 2, 3, 3, 1, 1, 3, 3]
# [0, 0, 2, 3, 3, 1, 1, 3, 3, 2]
class Solution:
    def trap(self, height: List[int]) -> int:
        lenn = len(height)
        if lenn <= 2:
            return 0
        l_max_walls = [0] * lenn
        r_max_walls = [0] * lenn

        l_wall, r_wall = 0, 0
        for l in range(lenn):
            r = lenn - 1 - l
            l_max_walls[l] = l_wall
            r_max_walls[r] = r_wall
            l_wall = max(l_wall, height[l])
            r_wall = max(r_wall, height[r])

        summ = 0
        for i in range(lenn):
            summ += max(min(l_max_walls[i], r_max_walls[i]) - height[i], 0)
        return summ