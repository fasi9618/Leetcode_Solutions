class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        ctr = 0
        k = 3

        if len(s) < 3:
            return 0

        if s[0] != s[1] and s[1] != s[2] and s[0] != s[2]:
            ctr += 1

        for i in range(k, len(s)):
            if s[i-k+1] != s[i-1] and s[i-1] != s[i] and s[i-k+1] != s[i]:
                ctr += 1

        return ctr
