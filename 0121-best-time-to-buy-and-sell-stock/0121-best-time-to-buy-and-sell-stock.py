class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        left = 0
        profit = 0
        for right in range(1, len(prices)):
            n_profit = prices[right] - prices[left]
            if n_profit < profit:
                if prices[left] > prices[right]:
                    left = right
            elif n_profit > profit:
                profit = n_profit
        
        return profit
