class Solution:
    def isPalindrome(self, x: int) -> bool:
        l = 0
        n = str(x)
        r = len(n)-1
        while l <= r :
            if n[l] != n[r]:
                return False
            else:
                l += 1 
                r -= 1    
        return True        
