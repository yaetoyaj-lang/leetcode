class Solution(object):
    def findDisappearedNumbers(self, nums):
        for number in nums:
            index = abs(number) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]

        return [index for index, number in enumerate(nums, start=1) if number > 0]

# Время O(n), память O(1)
