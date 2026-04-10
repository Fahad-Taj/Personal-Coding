# Leetcode 123
# Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        n = len(nums)
        xor = nums[0]
        for i in range(1, n):
            xor = xor ^ nums[i]

        return xor