from typing import List
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        prefix_map = {0: 1} # Prefix sum -> Frequency
        total = 0
        for num in nums:
            total += num
            if total - k in prefix_map:
                count += prefix_map[total - k]
            prefix_map[total] = prefix_map.get(total, 0) + 1

        return count

