"""
121. 买卖股票的最佳时机 · Easy
https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/

思路：一次遍历，维护历史最低买入价 min_price。对每个价格，先更新最低价，
再计算「今天卖出」的利润 price - min_price，用 max_profit 记录历史最大值。
同一天买入卖出利润为 0，因此先更新最低价不会影响答案。

复杂度：时间 O(n)，空间 O(1)
易错点：max_profit 初始为 0（允许不交易）；min_price 初始为无穷大。
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        return max_profit
