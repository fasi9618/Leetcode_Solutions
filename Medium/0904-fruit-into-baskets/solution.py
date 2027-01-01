class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        d = {}
        l, i,maxi = 0,0,0
        while i < len(fruits):
            if fruits[i]  in d :
                d[fruits[i]] += 1
            else:
                 d[fruits[i]] = 1         
            if len(d) > 2 :
                while len(d) > 2 :
                    d[fruits[l]] -= 1
                    if d[fruits[l]] == 0 :
                       del d[fruits[l]]
                    l += 1
            if len(d) <= 2 :
                maxi = max(maxi,i-l+1)
            i += 1
        return maxi  
                    

