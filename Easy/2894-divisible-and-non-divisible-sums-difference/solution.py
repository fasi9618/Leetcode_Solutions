class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        nums1 = []
        nums2 = []
        for i in range(1,n+1):
            if i % m != 0 :
                nums1.append(i) 
        a = sum(nums1)
        for i in range(1,n+1) :
            if i % m == 0 :
                nums2.append(i) 
        b = sum(nums2)
        return a - b
