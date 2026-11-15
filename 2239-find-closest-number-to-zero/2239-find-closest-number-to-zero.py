class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        m=float('inf')
        for i in range(len(nums)):
            if abs(nums[i])<abs(m) or (abs(nums[i])==abs(m) and nums[i]>m):
                m=nums[i] 
        return m