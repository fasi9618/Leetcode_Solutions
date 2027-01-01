class Solution(object):
    def characterReplacement(self, s: str, k: int) -> int:
        chars = [0] * 26
        maxlen = 0
        maxf = 0
        l = 0
        for r in range(len(s)):
            chars[ord(s[r]) - ord('A')] += 1
            maxf = max(maxf, chars[ord(s[r]) - ord('A')])
            if (r - l + 1) - maxf <= k:
                maxlen = max(maxlen, r - l + 1)
            else:
                chars[ord(s[l]) - ord('A')] -= 1
                l += 1

        return maxlen
