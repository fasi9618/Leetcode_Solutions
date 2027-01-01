class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        s = 0

        for i in range(k):
            s += nums[i]
        avg = s/k     
        maxi = avg
        for i in range(k,len(nums)):
            s = s- nums[i-k] + nums[i]
            avg = s/k
            maxi = max(avg,maxi)
        return maxi
