# Pattern: DP
# Time: O(n) | Space: O(1)
# Tripped up on: Max money is the max of the prev prev subarray + n or prev subarray.

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 = 0
        rob2 = 0
        for n in nums:
            temp = max(rob1 + n, rob2)
            rob1 = rob2
            rob2 = temp
        return rob2
