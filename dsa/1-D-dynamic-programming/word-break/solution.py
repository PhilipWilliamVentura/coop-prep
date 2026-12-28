# Pattern: DP
# Time: O(n * m * t) | Space: O(n) where n is length of the string, m the number of words in WordDict, and t the max length of any word in wordDict
# Tripped up on: Bottom up, have cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[-1] = True

        for i in range(len(s) - 1, -1, -1):
            for w in wordDict:
                if (i + len(w) <= len(s)) and s[i: i+len(w)] == w:
                    dp[i] = dp[i + len(w)]
                if dp[i]:
                    break
        return dp[0]

            