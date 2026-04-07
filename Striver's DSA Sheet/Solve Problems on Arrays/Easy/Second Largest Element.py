# Given an array, find the second smallest and second largest element in the array. Print ‘-1’ in the event that either of them doesn’t exist. 

import math
def second_largest_and_second_smallest(arr):
    maximum_element = -math.inf
    minimum_element = math.inf
    second_max = -math.inf
    second_min = math.inf
    
    for num in arr:
        if num > maximum_element:
            second_max = maximum_element
            maximum_element = num
        elif maximum_element > num > second_max:
            second_max = num
        
        elif num < minimum_element:
            second_min = minimum_element
            minimum_element = num

        elif minimum_element < num < second_min:
            second_min = num

    return [second_max, second_min]

arr = [1,9,8,3,4,5,1,47,98,39,83,65]
print(second_largest_and_second_smallest(arr))