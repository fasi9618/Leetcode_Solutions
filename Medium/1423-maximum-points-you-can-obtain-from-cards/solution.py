class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        lsum,rsum,maxi = 0,0,0
        n = len(cardPoints)
        for i in range(k):
            lsum += cardPoints[i]
        maxi = lsum 
        r = n-1
        for i in range(k-1, -1, -1):
            lsum -=  cardPoints[i]
            rsum += cardPoints[r]
            r -= 1
            maxi = max(maxi,lsum+rsum)
        return maxi    
        
