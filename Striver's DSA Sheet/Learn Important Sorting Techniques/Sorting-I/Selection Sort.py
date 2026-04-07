# Selection Sort
# Given an array of N integers, write a program to implement the Selection sorting algorithm.
# Time Complexity: O(n^2)
# Space Complexity: O(1)

def selection_sort(nums):
    n = len(nums)
    
    for pos in range(n - 1):
        min_position = pos

        for ptr in range(pos, n):
            if nums[ptr] < nums[min_position]:
                min_position = ptr

        nums[pos], nums[min_position] = nums[min_position], nums[pos]

arr = [1,5,3,2,2,5,7,8,4,3,1]
selection_sort(arr)
print(arr)