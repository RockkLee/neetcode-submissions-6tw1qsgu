# nums = [1,2,1,0,4,2,6], k = 3
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq: deque[int] = deque()

        res: list[int] = []
        l = 0
        for r in range (len(nums)):
            n = nums[r]
            
            # print(f"B: l:{l}, r:{r}, dq:{dq}")
            # Popping equal values erases
            # the count of how many copies of that maximum live in the window
            # So, `dq[-1] < ` is coorect, `dq[-1] <= ` is incoorect
            while dq and dq[-1] < n:
                dq.pop()
            dq.append(n)
            # print(f"A: l:{l}, r:{r}, dq:{dq}")

            if r - l + 1 > k:
                if nums[l] == dq[0]:
                    dq.popleft()
                l += 1
            if r - l + 1 == k:
                # print(f"len(dq):{len(dq)}")
                res.append(dq[0])
            # print(f"res:{res}")
        
        return res
