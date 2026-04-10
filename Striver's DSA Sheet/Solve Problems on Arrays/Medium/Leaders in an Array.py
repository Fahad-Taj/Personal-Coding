# A leader in an array is an element which is greater than all the elements to its right

from typing import List
class Solution:
    def returnLeaders(self, nums: List[int]) -> List[int]:
        if not nums:
            return []
        
        n = len(nums)
        leaders = [nums[-1]]
        max_element = nums[-1]
        for i in range(n-2, -1, -1):
            num = nums[i]
            if num > max_element:
                leaders.append(num)
                max_element = num

        return leaders[::-1]
    
sol = Solution()
inputs = [[4,7,1,0], [10,22,12,3,0,6]]
outputs = list(map(sol.returnLeaders, inputs))
print(outputs)