# 0 1 2 3 4 5 6
# l e c a b e e
#     l   r
# 
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        fq1 = defaultdict(int)
        for c in s1:
            fq1[c] += 1

        l = 0
        fq2 = defaultdict(int)
        for r in range(len(s2)):
            fq2[s2[r]] += 1
            if sum(fq2.values()) > sum(fq1.values()):
                fq2[s2[l]] -= 1
                if fq2[s2[l]] <= 0:
                    del fq2[s2[l]]
                l += 1
            if fq1.keys() == fq2.keys():
                is_equal = True
                for k in fq1:
                    if fq1[k] != fq2[k]:
                        is_equal = False
                if is_equal:
                    return True
        return False
