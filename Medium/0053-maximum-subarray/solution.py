class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        s = nums[0]
        maxi = s
        for i in range(1,len(nums)):
            if s + nums[i] < nums[i]:
                s = nums[i]    
            else :
                s = s + nums[i]
            maxi = max(s,maxi)       
        return maxi
            
