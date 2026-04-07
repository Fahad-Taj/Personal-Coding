# Bubble Sort
# Given an array of N integers, write a program to implement the Bubble Sorting algorithm.
# Time Complexity: O(n^2)
# Space Complexity: O(1)

def bubble_sort(nums):
    n = len(nums)
    
    if n < 1:
        return 

    for i in range(n):
        for j in range(n - i - 1):
            first_num = nums[j]
            second_num = nums[j + 1]

            if first_num > second_num:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
            
arr = [1,4,2,5,7,3,2]
bubble_sort(arr)
print(arr)

