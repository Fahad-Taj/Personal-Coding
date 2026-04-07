# Given an integer array nums, rotate the array to the left by one. 
def rotate_left(arr, k=1):
    k = k % len(arr)
    arr[:k] = reversed(arr[:k])
    arr[k:] = reversed(arr[k:])
    arr.reverse()

arr = [1,2,3]
rotate_left(arr)
print(arr)
rotate_left(arr)
print(arr)