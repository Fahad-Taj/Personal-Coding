# Insertion sort
# Given an array of integers called nums, sort the array in non-decreasing order using the insertion sort algorithm and return the sorted array. 
# Time Complexity: O(n^2)
# Space Complexity: O(1)

def insertion_sort(nums):
    n = len(nums)
    for pos in range(n):
        element = nums[pos]
        for ptr in range(pos, 0, -1):
            if nums[ptr] < nums[ptr - 1]:
                nums[ptr], nums[ptr - 1] = nums[ptr - 1], nums[ptr]


arr = [1,4,6,8,6,5,3,2]
insertion_sort(arr)
print(arr)
