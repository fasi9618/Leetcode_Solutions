class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d = {}

        for i in edges :
            for j in i:
                    if j in d :
                       d[j] += 1
                    else:
                       d[j] = 1
        for k in d :
            if d[k] == len(edges):
               return k
            
