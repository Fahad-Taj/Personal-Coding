# Given an array, we have to find the largest element in the array. 
def largest_element(arr):
    if not arr:
        return None

    n = len(arr)
    largest = arr[0]
    for i in range(1, n):
        if arr[i] > largest:
            largest = arr[i]

    return largest

arr = [1,9,8,3,4,5,1,47,98,39,83,65]
print(largest_element(arr))