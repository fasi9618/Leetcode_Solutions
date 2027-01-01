class Solution(object):
    def partitionLabels(self, s):
        n = len(s)
        ans = []
        d = {}
         
        for i in range(n):
            d[s[i]] = i
        start = 0
        end = 0

        for i in range(len(s)):
            end = max(end, d[s[i]])
            if i == end:
                ans.append(end - start + 1)
                start = i + 1
        return ans
