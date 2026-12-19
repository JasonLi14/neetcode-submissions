class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Idea: find the max in the first two days, then induction
        # Keep track of the minimum price ever encountered
        # Then, keep track of the maximum profit
        min_price = prices[0]
        max_profit = 0
        for p in prices:
            min_price = min(p, min_price)
            max_profit = max(max_profit, p - min_price)
        return max_profit
    