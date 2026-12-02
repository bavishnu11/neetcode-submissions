class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l=0
        r=1
        s=0
        while r<len(prices):
            a=prices[l]
            b=prices[r]
            if a<b:
                d=b-a
                s=max(s,d)
                r+=1
            else:
                l+=1
                if l==r:
                    r+=1
        return s

