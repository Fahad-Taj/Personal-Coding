# Leetcode 53
# Given an integer array nums, find the with the largest sum, and return its sum.

import math
from typing import List
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        ptr = 0
        total = -math.inf

        max_sum = -math.inf
        while ptr < n:
            if nums[ptr] + total < nums[ptr]:
                total = nums[ptr]

            else:
                total += nums[ptr]
            
            max_sum = max(max_sum, total)
            ptr += 1

        return max_sum

sol = Solution()
inputs = [[-2,1,-3,4,-1,2,1,-5,4], [1], [5,4,-1,7,8], [2,3,5,-2,7,-4], [-2,-3,-7,-2,-10,-4]]
outputs = list(map(sol.maxSubArray, inputs))
print(outputs)

        