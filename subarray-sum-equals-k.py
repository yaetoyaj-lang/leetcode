class Solution(object):
    def subarraySum(self, nums, k):
        prefix_counts = {0: 1}
        prefix = 0
        result = 0

        for number in nums:
            prefix += number
            result += prefix_counts.get(prefix - k, 0)
            prefix_counts[prefix] = prefix_counts.get(prefix, 0) + 1

        return result

# Время O(n), память O(n)
