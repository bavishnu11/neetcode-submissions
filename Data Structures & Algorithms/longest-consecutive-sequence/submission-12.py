class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        nums=set(nums)
        a=0
        b=1
        for i in nums:
            if i-1 not in nums:
                while i+1 in nums:
                    b+=1
                    i+=1
                a=max(a,b)
                b=1
        return a