from typing import List

class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        if not nums:
            return 0
        return k * (max(nums) - min(nums))
