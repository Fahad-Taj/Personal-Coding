# Given an array arr[] of size n-1 with distinct integers in the range of [1, n]. This array represents a permutation of the integers from 1 to n with one element missing. Find the missing element in the array.

def missing_number(nums):
    n = len(nums) + 1
    return n*(n+1) //2 - sum(nums)

nums = [8,2,4,5,3,7,1]
print(missing_number(nums))