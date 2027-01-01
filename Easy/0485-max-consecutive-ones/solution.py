class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        length = 0 
        l  = 0
        for r in range(len(nums)):
            if nums[r] != 1 and r >= l:
                l = r+ 1          
            elif nums[r] == 1:
                length = max(length , r-l+1)
        return length 
