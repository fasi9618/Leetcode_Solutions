class Solution:
    def countDigits(self, num: int) -> int:
        temp = num
        ct = 0
        while (num > 0):
            digit = num % 10
            num = num // 10
            if temp % digit == 0 and digit != 0 :
                ct += 1
        return ct        
           
