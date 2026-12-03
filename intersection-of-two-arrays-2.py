from collections import Counter


class Solution(object):
    def intersect(self, nums1, nums2):
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        remaining = Counter(nums1)
        result = []

        for number in nums2:
            if remaining[number] > 0:
                result.append(number)
                remaining[number] -= 1

        return result

# Время O(m + n), память O(min(m, n))
