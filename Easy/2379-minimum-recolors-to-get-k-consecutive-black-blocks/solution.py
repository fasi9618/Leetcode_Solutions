class Solution(object):
    def minimumRecolors(self, blocks, k):
        n = len(blocks)
        ct = 0
        for i in range(k):
            if blocks[i] == 'W':
                ct +=1
        mini = ct
        for i in range(k,n):
            if blocks[i] == 'W':
                ct +=1
            if blocks[i-k] == 'W':
                ct -=1
            mini = min(mini,ct)
        return mini                 

               
