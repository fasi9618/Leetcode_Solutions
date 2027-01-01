class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        d = {}
        w = {}
        ans = []

        for i in p:
            d[i] = d.get(i, 0) + 1

        l = 0

        for r in range(len(s)):
            w[s[r]] = w.get(s[r], 0) + 1

            if r-l+1 == len(p):

                if w == d:
                    ans.append(l)

                w[s[l]] -= 1

                if w[s[l]] == 0:
                    del w[s[l]]

                l += 1

        return ans
