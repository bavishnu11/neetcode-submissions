class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        j=len(heights)-1
        a=0
        while i<j:
            b=min(heights[i],heights[j])*(j-i)
            a=max(a,b)
            if heights[i]>heights[j]:
                j-=1
            else:
                i+=1
        return a