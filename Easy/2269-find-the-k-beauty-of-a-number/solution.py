class Solution(object):
    def divisorSubstrings(self, num, k):
        s = str(num)
        n = len(s)
        ct = 0
        sub = int(s[:k])
        if sub != 0 and num % sub == 0:
            ct += 1
        for i in range(k, n):
            sub = int(s[i-k+1:i+1])
            if sub != 0 and num % sub == 0:
                ct += 1
        return ct
