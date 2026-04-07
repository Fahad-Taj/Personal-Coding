# Given an integer array sorted in non-decreasing order, remove the duplicates in place such that each unique element appears only once. The relative order of the elements should be kept the same.
# If there are k elements after removing the duplicates, then the first k elements of the array should hold the final result. It does not matter what you leave beyond the first k elements. 

def remove_duplicates(arr):
    n = len(arr)
    pos = 1
    for ptr in range(1, n):
        if arr[ptr] == arr[ptr - 1]:
            continue
        
        arr[pos] = arr[ptr]
        pos += 1
    
    return pos

    
arr = [1,2,2,3,4,5,5,5,6,6,7,8,9]
print(remove_duplicates(arr))
print(arr)