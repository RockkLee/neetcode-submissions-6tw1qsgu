from collections import *

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        if beginWord == endWord:
            return 0
        wdic: dict[str,list[str]] = defaultdict(list)
        # hot -> *ot, h*t, ho*; dot -> *ot, d*t, do*
        # {*ot: [hot, dot, ...], ...}
        for w in wordList:
            for i in range(len(w)):
                key = w[:i] + "*" + w[i+1:]
                wdic[key].append(w)

        # the definition of the question counts `beginWord` as 1 step
        res = 1     
        seen: set[str] = set()
        dq: deque[str] = deque()
        dq.append(beginWord)
        while dq:
            # Drain only the current BFS branchs first
            # before moving to the next node and incrementing `res`
            for _ in range(len(dq)):
                w = dq.popleft()
                seen.add(w)
                # Since we drain all the branches first before moving to the next node
                # if `endWord` is reachable,
                # the first one reaches the endWord is the shortest path
                if w == endWord:
                    return res
                for i in range(len(w)):
                    key = w[:i] + "*" + w[i+1:]
                    for neighbor in wdic[key]:
                        if neighbor not in seen:
                            dq.append(neighbor)
            res += 1 
        return 0
