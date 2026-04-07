# Given an array of size n, write a program to check if the given array is sorted in (ascending / Increasing / Non-decreasing) order or not. If the array is sorted then return True, Else return False.
def is_array_sorted(arr):
    n = len(arr)
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            return False

    return True

# Brute Solution for leetcode 1752:
class Solution:
    def is_array_sorted(self, arr):
        n = len(arr)
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                return False
        return True

    def rotate_array_by_k_places(self, nums, k):
        return nums[k:] + nums[:k]

    def check(self, nums: List[int]) -> bool:
        n = len(nums)
        for i in range(n):
            rotated_array = self.rotate_array_by_k_places(nums, i)
            if self.is_array_sorted(rotated_array):
                return True

        return False

arr = [1,2,3,4,5,6,4,3,5,8,9]
arr2 = [1,2,3,4,5,6]

print(is_array_sorted(arr))
print(is_array_sorted(arr2))