class Solution:
    def magicalString(self, n: int) -> int:
        s=[1,2,2]
        i=2
        while len(s)<n:
            prev=s[-1]
            curr=3-prev
            count=s[i]
            s.extend([curr]*count)
            i+=1
        return s[:n].count(1)
        