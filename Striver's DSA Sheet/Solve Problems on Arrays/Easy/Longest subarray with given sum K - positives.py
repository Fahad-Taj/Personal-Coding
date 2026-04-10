# Problem Statement: Given an array nums of size n and an integer k, find the length of the longest sub-array that sums to k. If no such sub-array exists, return 0. 

# Brute force (O(n^2))
def longest_subarray_with_sum_k_brute(nums, k):
    n = len(nums)
    max_length = 0
    for i in range(n):
        total = 0
        for j in range(i, n):
            total += nums[j]

            if total == k:
                max_length = max(max_length, j - i + 1)
                break
        
    return max_length

# Optimal (O(n))
def longest_subarray_with_sum_k_optimzed(nums, k):
    n = len(nums)
    hash_map = {}

    total = 0
    max_length = 0
    for i, num in enumerate(nums):
        total += num
        if total - k in hash_map:
            max_length = max(max_length, i - hash_map[total - k] )
        
        if total not in hash_map:
            hash_map[total] = i

    return max_length


inputs = [([10,5,2,7,1,9], 15), ([-3,2,1], 6)]
outputs = list(map(lambda x: longest_subarray_with_sum_k_optimzed(x[0], x[1]), inputs))
print(outputs)