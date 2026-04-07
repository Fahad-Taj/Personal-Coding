#  Given an array, and an element num the task is to find if num is present in the given array or not. If present print the index of the element or print -1. 
def linear_search(arr, val):
    for i, num in enumerate(arr):
        if num == val:
            return i 

    return -1