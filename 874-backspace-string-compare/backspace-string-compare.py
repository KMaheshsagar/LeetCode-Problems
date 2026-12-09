class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        a=''
        b=''
        for i in s:
            if i=="#":
                a=a[:-1]
            else:
                a+=i
        for j in t:
            if j=='#':
               b=b[:-1]
            else:
                b+=j
        return a==b