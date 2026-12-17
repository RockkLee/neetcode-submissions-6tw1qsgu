class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dic: dict[int, list[int]] = defaultdict(list)
        for ls in prerequisites:
            dic[ls[0]].append(ls[1])
        
        # state val: 0=non-visited, 1=visiting, 2=visited
        states: dict[int, int] = dict()
        for n in range(numCourses):
            states[n] = 0
      
        def dfs(n: int) -> bool:
            if states[n] == 1:
                return False
            if states[n] == 2:
                return True
            states[n] = 1 
            for course in dic[n]:
                if not dfs(course):
                    return False
            states[n] = 2
            return True
        
        for n in range(numCourses):
            if not dfs(n):
                return False
        return True
