class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ct1 = [0]*26
        ct2 = [0]*26
        
        for i in s:
            ct1[ord(i) - ord('a')] += 1
        for i in t :
            ct2[ord(i) - ord('a')] += 1

        return ct1 == ct2        
