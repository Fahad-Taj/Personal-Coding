# Given an array of integers, rotating array of elements by k elements either left or right.
def rotate_left_by_k_places(arr, k=1):
    k = k % len(arr)
    arr[k:] = reversed(arr[k:])
    arr[:k] = reversed(arr[:k])
    arr.reverse()

