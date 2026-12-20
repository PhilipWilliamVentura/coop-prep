# Pattern: DP
# Time: O(n^2) | Space: O(n)
# Tripped up on: Use the center to check if its a palindrome. Odd and even case
# Better solution that is O(n) use Manacher's algo. Should learn in the future.

class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0

        for i in range(len(s)):
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if resLen < (r-l+1):
                    res = s[l:r+1]
                    resLen += 1
                l -= 1
                r += 1
            
            l, r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if resLen < (r-l+1):
                    res = s[l:r+1]
                    resLen += 1
                l -= 1
                r += 1
        return res

