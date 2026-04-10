# Problem Statement: Given an array containing both positive and negative integers, we have to find the length of the longest subarray with the sum of all elements equal to zero. 

def longest_subarray_with_sum_0(nums):
    total = 0
    max_length = 0
    hash_map = {}
    for i, num in enumerate(nums):
        total += num

        if total == 0:
            max_length = i + 1

        if total in hash_map:
            max_length = max(max_length, i - hash_map[total])
        else:
            hash_map[total] = i

    return max_length

inputs = [[9, -3, 3, -1, 6, -5], [6, -2, 2, -8, 1, 7, 4, -10]]
outputs = list(map(longest_subarray_with_sum_0, inputs))
print(outputs)