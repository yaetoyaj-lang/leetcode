class Solution(object):
    def longestConsecutive(self, nums):
        numbers = set(nums)
        longest = 0

        for start in numbers:
            if start - 1 in numbers:
                continue

            end = start + 1
            while end in numbers:
                end += 1

            longest = max(longest, end - start)

        return longest

# Время O(n), память O(n)
