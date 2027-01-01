class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        d = {}

        for i in nums:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1

        s = sorted(d.items(), key=lambda x: x[1], reverse=True)

        res = []

        for i in range(k):
            res.append(s[i][0])

        return res
