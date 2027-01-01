class Solution(object):
    def intersection(self, nums1, nums2):
        s1 = set()

        for i in range(len(nums1)):
            s1.add(nums1[i])

        l = []

        for i in range(len(nums2)):
            if nums2[i] not in l and nums2[i] in s1:
                l.append(nums2[i])

        return l
