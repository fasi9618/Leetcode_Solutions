class Solution(object):
    def lastStoneWeight(self, stones):
        l = []
        for i in stones:
            l.append(-i)
        heapq.heapify(l)
        while(len(l)>1):
            first = -heapq.heappop(l)
            second = -heapq.heappop(l)
            if (first != second):
                heapq.heappush(l,-(first - second))
        if (len(l) == 0):
            return 0
        else:
            return -l[-1]
