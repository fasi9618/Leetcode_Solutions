class Solution:
    def f(self, s, k):
        d = {}
        l = 0
        ct = 0

        for r in range(len(s)):
            d[s[r]] = d.get(s[r], 0) + 1
            if len(d) > k :
                while len(d) > k:
                    d[s[l]] -= 1

                    if d[s[l]] == 0:
                        del d[s[l]]

                    l += 1

            ct += r - l + 1

        return ct

    def numberOfSubstrings(self, s: str) -> int:
        return self.f(s, 3) - self.f(s, 2)

        # FOR EXACTLY 3 DISTINCT  = ATMOST 3 DISTINT = ATMOST 2 DISTINCT (APPROACH SAME AS FRUITS AND BASKETS)
