class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        a=[-1]*len(nums1)
        s=0
        for i in nums1:
            b=nums2.index(i)
            for j in range(b,len(nums2)):
                if nums2[j]>i:
                    a[s]=nums2[j]
                    break
            s+=1
        return a