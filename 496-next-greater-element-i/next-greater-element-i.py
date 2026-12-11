class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        ans=[]
        d={}
        for i in nums2:
            while stack and stack[-1]<i:
                a=stack.pop()
                d[a]=i
            stack.append(i)
        for i in nums1:
            if i in d.keys():
                ans.append(d[i])
            else:
                ans.append(-1)
        return ans
            