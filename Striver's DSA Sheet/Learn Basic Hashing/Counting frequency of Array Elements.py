# Given an array, we have found the number of occurrences of each element in the array.

def count_frequencies(nums):
    freq_map = {}
    for num in nums:
        freq_map[num] = freq_map.get(num, 0) + 1
    return freq_map

