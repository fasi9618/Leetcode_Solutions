class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        ct = 0
        for i in fruits :
            for j in range(len(baskets)):
                if i <= baskets[j] :
                   baskets[j] = 0
                   break 
            else:
                ct +=  1
        return ct        

           
                   
