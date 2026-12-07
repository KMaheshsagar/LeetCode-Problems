class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len(nums)
        nums.reverse()
        k=k%n
        s=0
        e=k-1
        while s<e:
            nums[s],nums[e]=nums[e],nums[s]
            s+=1
            e-=1
        s=k
        e=n-1
        while s<e:
            nums[s],nums[e]=nums[e],nums[s]
            s+=1
            e-=1
        return nums
        