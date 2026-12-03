class Solution(object):
    def missingNumber(self, nums):
        for expected, number in enumerate(sorted(nums)):
            if number != expected:
                return expected

        return len(nums)

# Время O(n log n), память O(n)
