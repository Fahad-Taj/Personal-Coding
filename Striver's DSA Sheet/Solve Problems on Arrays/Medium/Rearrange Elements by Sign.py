# Leetcode 2149
# You are given a 0-indexed integer array nums of even length consisting of an equal number of positive and negative integers.
# You should return the array of nums such that the array follows the given conditions:

# 1.Every consecutive pair of integers have opposite signs.
# 2.For all integers with the same sign, the order in which they were present in nums is preserved.
# 3.The rearranged array begins with a positive integer.

# Return the modified array after rearranging the elements to satisfy the aforementioned conditions.

class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [None] * n
        
        pos_ptr = 0
        neg_ptr = 1

        for num in nums:
            if num >= 0:
                res[pos_ptr] = num
                pos_ptr += 2

            else:
                res[neg_ptr] = num
                neg_ptr += 2

        return res

            
            

