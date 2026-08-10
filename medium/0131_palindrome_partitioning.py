# 131. Palindrome Partitioning
# https://leetcode.com/problems/palindrome-partitioning/
# Difficulty: Medium
# Pattern: Backtracking - try every prefix, recurse if palindrome

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        part = []

        def isPalindrome(sub):
            return sub == sub[::-1]

        def dfs(i):
            if i >= len(s):
                res.append(part[:])
                return
            for j in range(i, len(s)):
                if isPalindrome(s[i:j+1]):
                    part.append(s[i:j+1])
                    dfs(j+1)
                    part.pop()

        dfs(0)
        return res