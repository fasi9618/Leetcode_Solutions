class Solution(object):
    def sortColors(self, nums):
         n = len(nums)
         l = 0
         r = n-1
         i = 0
         while(i<=r):
            if(nums[i] == 0):
                nums[l],nums[i] = nums[i],nums[l]
                i+=1
                l+=1
            elif(nums[i] == 1):
                i+=1
            elif(nums[i] == 2):
                nums[i],nums[r] = nums[r],nums[i]
                r-=1
            
         return nums
