import itertools
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        a=[]
        a.append([])
        for i in range(1,len(nums)+1):
            for c in itertools.combinations(nums,i):
                a.append(c)
        return a