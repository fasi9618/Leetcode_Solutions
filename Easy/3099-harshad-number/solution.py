class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s = 0 
        t = x
        while (x > 0) :
            dig = x % 10 
            s += dig 
            x = x // 10 
        if t % s == 0 :
            return s 
        else :
            return -1     
