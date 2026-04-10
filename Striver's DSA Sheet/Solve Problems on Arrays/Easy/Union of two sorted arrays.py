# Given two sorted arrays, arr1, and arr2 of size n and m. Find the union of two sorted arrays.

# 1. Using Map
def union_of_two_sorted_arrays_map(arr1, arr2, m, n):
    hash_map = {}
    for num in arr1:
        if num not in hash_map:
            hash_map[num] = 1

        
    for num in arr2:
        if num not in hash_map:
            hash_map[num] = 1

    return hash_map.keys()

# Using Set
def union_of_two_sorted_arrays_set(arr1, arr2, m, n):
    seen = set()
    for num in arr1:
        if num not in seen:
            seen.add(num)

    for num in arr2:
        if num not in seen:
            seen.add(num)

    return list(seen)

# Using Two pointers - optimal
def union_of_two_sorted_arrays_two_pointers(arr1, arr2, m, n):
    union = []
    ptr1, ptr2 = 0, 0
    while ptr1 < m and ptr2 < n:
        while ptr1 > 0 and arr1[ptr1] == arr1[ptr1 - 1]:
            ptr1 += 1
        
        while ptr2 > 0 and arr2[ptr2] == arr2[ptr2 - 1]:
            ptr2 += 1

        if arr1[ptr1] < arr2[ptr2]:
            union.append(arr1[ptr1])
            ptr1 += 1
        
        elif arr1[ptr1] > arr2[ptr2]:
            union.append(arr2[ptr2])
            ptr2 += 1

        else:
            union.append(arr1[ptr1])
            ptr1 += 1
            ptr2 += 1

    while ptr1 < m:
        if ptr1 == 0 or arr1[ptr1] != arr1[ptr1 - 1]
            union.append(arr1[ptr1])
        ptr1 += 1

    while ptr2 < n:
        if ptr2 == 0 or arr2[ptr2] != arr2[ptr2 - 1]:
            union.append(arr2[ptr2])
        ptr2 += 1

    return union

arr1 = [1,2,2,4,5,6,8,9]
arr2 = [1,3,4,5,7,7,8,9]
union = union_of_two_sorted_arrays_two_pointers(arr1, arr2, len(arr1), len(arr2))
print(union)

    
        l