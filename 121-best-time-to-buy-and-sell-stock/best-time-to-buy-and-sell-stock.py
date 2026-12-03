class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        min_price=float('inf') #price[0] also we can use
        profit=0

        for price in prices:

            if price<min_price:
             min_price=price

            current_profit=price-min_price

            if current_profit>profit:
             profit=current_profit

        return profit