class Solution(object):
    def singleNumber(self, nums):
        result = 0

        for number in nums:
            result ^= number

        return result

# Время O(n), память O(1)
