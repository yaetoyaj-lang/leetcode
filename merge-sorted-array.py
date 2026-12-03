class Solution(object):
    def merge(self, nums1, m, nums2, n):
        first_index = m - 1
        second_index = n - 1
        write_index = m + n - 1

        while second_index >= 0:
            if first_index >= 0 and nums1[first_index] > nums2[second_index]:
                nums1[write_index] = nums1[first_index]
                first_index -= 1
            else:
                nums1[write_index] = nums2[second_index]
                second_index -= 1

            write_index -= 1

# Время O(m + n), память O(1)
