class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, length = 0, 1
        n = len(s)
        for c in range(n):
            for l, r in ((c, c), (c, c + 1)):
                while l >= 0 and r < n and s[l] == s[r]:
                    l -= 1
                    r += 1
                if r - l - 1 > length:
                    start, length = l + 1, r - l - 1
        return s[start:start + length]
