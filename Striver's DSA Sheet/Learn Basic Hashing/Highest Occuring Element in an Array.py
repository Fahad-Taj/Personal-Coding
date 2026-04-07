# Leetcode 1838. Frequency of the Most Frequent Element
# The frequency of an element is the number of times it occurs in an array.
# You are given an integer array nums and an integer k. In one operation, you can choose an index of nums and increment the element at that index by 1.
# Return the maximum possible frequency of an element after performing at most k operations.

class Solution:
    def maxFrequency(self, nums, k):
        nums.sort()
        n = len(nums)
        left, right = 0, 0

        max_count = 1
        max_element = nums[0]

        while right < n:
            if max_element < nums[right]:
                difference = nums[right] - max_element
                k -= (right - left) * difference
                max_element = nums[right]

            elif max_element > nums[right]:
                difference = max_element - nums[right]
                k -= difference

            while k < 0:
                k += max_element - nums[left]
                left += 1

            max_count = max(max_count, right - left + 1)
            right += 1
        
        return max_count