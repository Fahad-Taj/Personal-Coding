from typing import List
class Solution:
    def longestSequence(self, nums: List[int]) -> int:
        st = set(nums)

        res = 0
        for num in nums:
            if num - 1 not in st:
                cnt = 1
                i = 1
                while num + i in st:
                    cnt += 1
                    i += 1
                res = max(res, cnt)

        return res

sol = Solution() 
inputs = [[100, 4, 200, 1, 3, 2], [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]]
outputs = list(map(sol.longestSequence, inputs))
print(outputs)
