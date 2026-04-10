# Leetcode 1
# Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        for i, num in enumerate(nums):
            if target - num in hash_map:
                return [hash_map[target - num], i]
            
            hash_map[num] = i

sol = Solution()
inputs = [([2,7,11,15], 9), ([3,2,4], 6), ([3,3], 6)]
outputs = list(map(lambda x: sol.twoSum(x[0], x[1]), inputs))
print(outputs)