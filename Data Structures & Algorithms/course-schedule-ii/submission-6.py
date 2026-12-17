# 0 -> 1 -> 3
# 2 --/
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        nxts: set[int] = set()
        nxtdic: dict[int, list[int]] = defaultdict(list)
        predic: dict[int, list[int]] = defaultdict(list)
        for ls in prerequisites:
            node, nxt = ls[1], ls[0]
            nxts.add(nxt)
            nxtdic[node].append(nxt)
            predic[nxt].append(node)
        
        # state val: 0=non-visited, 1=visiting, 2=visited
        states: dict[int, int] = dict()
        for n in range(numCourses):
            states[n] = 0

        path: list[int] = []

        def dfs(n: int) -> bool:
            if states[n] == 1:
                return False
            if states[n] == 2:
                return True
            states[n] = 1
            path.append(n)
            for course in nxtdic[n]:
                pre_done = True
                for pre in predic[course]:
                    if states[pre] == 0:
                        pre_done = False
                        break
                if not pre_done:
                    continue
                if not dfs(course):
                    return False
            states[n] = 2
            return True

        for n in range(numCourses):
            if n in nxts:
                continue
            if not dfs(n):
                return []
        return path if len(path) == numCourses else []