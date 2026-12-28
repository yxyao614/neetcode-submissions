class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        currMin = 0
        res = 0
        for i, p in enumerate(prices):
            if i == 0:
                currMin = p
                continue
            profit = p - currMin
            print(profit)
            res = max(res, profit)
            currMin = min(currMin, p)
        return res
