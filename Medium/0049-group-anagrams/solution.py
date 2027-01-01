from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        for i in strs:
            ct = [0]*26
            for c in i :
                ct[ord(c) - ord('a')] += 1
            d[tuple(ct)].append(i)
        return list(d.values())
