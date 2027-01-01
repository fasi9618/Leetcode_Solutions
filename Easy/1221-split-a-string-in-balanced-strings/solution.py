class Solution:
    def balancedStringSplit(self, s: str) -> int:
        ans = 0
        ct = 0
        for i in s :
            if i == 'R' :
               ct -= 1
            else :
                ct += 1 
            if ct == 0 :
                ans += 1 
        return ans        
                       
