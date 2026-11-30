class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hm = {}
        for i,num in enumerate(nums):
            complement = target - num
            if complement in hm:
                return [hm[complement], i]
            hm[num] = i
        return []        