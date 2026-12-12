class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        dic: dict[str, list[str]] = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }
        
        path, res = [], []
        lenn = len(digits)
        if lenn == 0:
            return []

        def dfs(i: int):
            if i >= lenn:
                res.append("".join(path))
                return

            d = digits[i]
            for n in dic[d]:
                path.append(n)
                dfs(i + 1)
                path.pop()

        dfs(0)
        return res
