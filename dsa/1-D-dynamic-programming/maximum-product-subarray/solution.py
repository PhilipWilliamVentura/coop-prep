# Pattern: DP
# Time: O(n) | Space: O(1)
# Tripped up on: find min and max of subarrays to keep track of max prod.

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        curMax, curMin = 1, 1
        for n in nums:
            tmp = curMax
            curMax = max(n * curMax, n * curMin, n)
            curMin = min(n * tmp, n * curMin, n)
            res = max(res, curMax)
        return res
           

        
