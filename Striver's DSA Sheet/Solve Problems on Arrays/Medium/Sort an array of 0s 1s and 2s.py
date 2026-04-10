# Leetcode 75
# Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.
# We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

from typing import List
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        left, right = 0, n - 1
        i = 0
        while i <= right:
            num = nums[i]
            if num == 0:
                nums[left], nums[i] = nums[i], nums[left]
                left += 1
                i += 1
            
            elif num == 2:
                nums[right], nums[i] = nums[i], nums[right]
                right -= 1

            else:
                i += 1

sol = Solution()
inputs = [[2,0,2,1,1,0], [2,0,1]]
sol.sortColors(inputs[0])
sol.sortColors(inputs[1])
print(inputs)
