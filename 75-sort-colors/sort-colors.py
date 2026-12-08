class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        f_arr=[0]*3
        for i in range(0,len(nums)):
            f_arr[nums[i]]+=1
        j=0
        for i in range(0,len(f_arr)):
            while f_arr[i]:
                nums[j]=i
                j+=1
                f_arr[i]-=1
                
