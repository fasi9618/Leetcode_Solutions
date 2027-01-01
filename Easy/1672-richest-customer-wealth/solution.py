class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        n = len(accounts)
        s = 0
        maxi = 0 
        for j in range(n):
            s = 0
            for i in range(len(accounts[j])):             
                s += accounts[j][i]
            maxi = max(maxi,s)    
        return maxi
