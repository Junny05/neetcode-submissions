class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, sell = 0, 1
        maxProfit = 0

        while sell < len(prices):
            if prices[sell] >= prices[buy]:
                profit = prices[sell] - prices[buy]
                maxProfit = max(profit, maxProfit)
            else:
                buy = sell
            sell += 1
        return maxProfit if maxProfit > 0 else 0            