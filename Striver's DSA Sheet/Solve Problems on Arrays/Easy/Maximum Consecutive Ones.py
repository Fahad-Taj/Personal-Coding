# Leetcode - 485
# Given a binary array nums, return the maximum number of consecutive 1's in the array.

class Solution:
    def findMaxConsecutiveOnes(self, nums):
        max_streak = 0
        curr_streak = 0
        for num in nums:
            if num == 1:
                curr_streak += 1

            else:
                max_streak = max(max_streak, curr_streak)
                curr_streak = 0

        if curr_streak > max_streak:
            return curr_streak

        return max_streak
    

inputs = [[1,1,0,1,1,1], [1,0,1,1,0,1]]
sol = Solution()
outputs = list(map(sol.findMaxConsecutiveOnes, inputs))
print(outputs)
