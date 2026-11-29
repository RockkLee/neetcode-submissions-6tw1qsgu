class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        lenn = len(prices)
        max_profit, min_price = 0, 100
        for r in range(lenn):
            if prices[r] <= min_price:
                l = r
                min_price = prices[l]
            max_profit = max(max_profit, prices[r] - min_price)
        return max_profit
