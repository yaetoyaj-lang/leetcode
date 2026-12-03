class Solution(object):
    def intersection(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        return list(set(nums1).intersection(nums2))

# Время O(m + n), память O(min(m, n))
