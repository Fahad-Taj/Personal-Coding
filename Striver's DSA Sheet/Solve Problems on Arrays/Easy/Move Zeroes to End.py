# You are given an array of integers, your task is to move all the zeros in the array to the end of the array and move non-negative integers to the front by maintaining their order. 
def move_zeroes_to_end(arr):
    n = len(arr)
    pos = 0
    for ptr in range(0, n):
        if arr[ptr] != 0:
            arr[pos] = arr[ptr]
            pos += 1

    while pos != n:
        arr[pos] = 0
        pos += 1