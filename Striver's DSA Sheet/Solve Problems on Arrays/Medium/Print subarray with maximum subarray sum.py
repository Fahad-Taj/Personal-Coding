import math
from typing import List
class Solution:
    def maxSubarray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        curr_sum = -math.inf
        max_sum = -math.inf

        max_subarray_indices = [0,0]
        left, right = 0, 0
        for i, num in enumerate(nums):
            if num + curr_sum < num:
                left = i
                right = i
                curr_sum = num

            else:
                curr_sum += num
                right += 1
            
            if curr_sum > max_sum:
                max_sum = curr_sum
                max_subarray_indices = [left, right]

        return nums[max_subarray_indices[0]:max_subarray_indices[1] + 1]

sol = Solution()
inputs = [[-2,1,-3,4,-1,2,1,-5,4], [1], [5,4,-1,7,8], [2,3,5,-2,7,-4], [-2,-3,-7,-2,-10,-4]]
outputs = list(map(sol.maxSubarray, inputs))
print(outputs)

            
