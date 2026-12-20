class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        minbuy = prices[0]
        for sell in prices:
            res = max(res,sell-minbuy)
            minbuy = min(minbuy,sell)
        return res
        