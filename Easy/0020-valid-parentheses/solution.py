class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)
        
        if len(s) <= 1:
            return False 
        if s[0] in ")]}" or s[n-1] in "({[":
            return False
        l = []
        for i in s:
            if i in "[({":
                l.append(i)
            elif i == ")" and l and l[-1] == '(':
                l.pop()
            elif i == "}" and l and l[-1] == "{":
                l.pop()
            elif i == "]" and l and l[-1] =="[":
                l.pop()
            else:
                return False
        if  l :
            return False      
        return True   

