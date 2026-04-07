# You are given an array. The task is to reverse the array and print it.
def reverse_array(array, left, right):
    if left >= right:
        return
    
    array[left], array[right] = array[right], array[left]

    reverse_array(array, left + 1, right - 1)


arr = [1, 2, 3, 4, 5]
reverse_array(arr, 0, len(arr) - 1)
print(arr)

    
    

