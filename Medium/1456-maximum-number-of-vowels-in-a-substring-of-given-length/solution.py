class Solution(object):
    def maxVowels(self, s, k):
        n = len(s)
        vowel = ['a','e','i','o','u']
        ct = 0
        for i in range(k):
            if (s[i] in vowel):
                ct +=1
        maxi = ct        
        for i in range(k, n):
          if s[i] in vowel:
            ct +=1
          if s[i-k]  in vowel:
            ct -=1
          maxi = max(maxi,ct)  
        return maxi      

         
