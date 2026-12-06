class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit = 0
        minprice = prices[0]
        maxprice = prices[0]
        for i, val in enumerate(prices):
            if val < minprice:
                minprice = val
            profit = val - minprice
            if profit > maxprofit:
                maxprofit = profit
        return maxprofit
            