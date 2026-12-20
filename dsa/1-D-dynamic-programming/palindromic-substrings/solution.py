# Pattern: DP
# Time: O(n^2) | Space: O(1)
# Tripped up on: Use the center to check if its a palindrome. Odd and even case
# Better solution that is O(n) use Manacher's algo. Should learn in the future.

class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        for i in range(len(s)):
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
            
            l, r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

        return count
