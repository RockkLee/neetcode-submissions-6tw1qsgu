class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        heapq.heapify(nums)
        while len(nums) > k:
            heapq.heappop(nums)
        self.hp = nums

    def add(self, val: int) -> int:
        if len(self.hp) < self.k:
            heapq.heappush(self.hp, val)
        else:
            heapq.heappushpop(self.hp, val)
        return self.hp[0]
