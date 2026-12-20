# Pattern: DP
# Time: O(n) | Space: O(1)
# Tripped up on: Reuse house robber 1 code, split between nums[:-1] and nums[1:]

class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[-1]

        arr1, arr2 = 0, 0
        def hr1(arr):
            rob1, rob2 = 0, 0
            for n in arr:
                temp = max(rob1 + n, rob2)
                rob1 = rob2
                rob2 = temp
            return rob2
        
        arr1 = hr1(nums[1:])
        arr2 = hr1(nums[:-1])
        return max(arr1, arr2)
