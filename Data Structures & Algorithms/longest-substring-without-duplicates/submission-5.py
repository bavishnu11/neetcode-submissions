class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a=""
        c=0
        d=0
        e=0
        while c<len(s):
            if s[c] not in a:
                a+=s[c]
                e+=1
            else:
                d=max(e,d)
                a=a[a.index(s[c])+1:]
                a+=s[c]
                e=len(a)
            c+=1
        d=max(e,d)
        return d

            