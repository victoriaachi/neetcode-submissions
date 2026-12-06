class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0;
        buy = prices[0];
        sell = prices[0];
        max_profit = 0
        buymin = prices[0];
        buyindex = 0
        sellindex = 0
        for i, val in enumerate(prices):
            if (val < buymin):
                buymin = val
                buyindex = i
            profit = val - buymin;
            if (profit > max_profit): 
                max_profit = profit;
        return max_profit;
    # buy/min has to be smaller index than sell/max