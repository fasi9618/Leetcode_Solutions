class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        r = 0
        for l in range(len(nums)):
            if nums[l]  == nums[r]:
                pass 
            else :
                r += 1 
                nums[r] = nums[l]
               
        return r + 1 
