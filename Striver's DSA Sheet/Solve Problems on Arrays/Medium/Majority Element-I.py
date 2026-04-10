# Leetcode 169
# Given an array nums of size n, return the majority element.
# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        curr_element = nums[0]
        count = 1

        for num in nums:
            if num == curr_element:
                count += 1

            else:
                count -= 1

            if count == 0:
                curr_element = num
                count = 1

        return curr_element
    

    