class Solution(object):
    def removeDuplicates(self, nums):
        unique_count = 0

        for number in nums:
            if unique_count == 0 or number != nums[unique_count - 1]:
                nums[unique_count] = number
                unique_count += 1

        return unique_count

# Время O(n), память O(1)
