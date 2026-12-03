class Solution(object):
    def twoSum(self, nums, target):
        index_by_number = {}

        for index, number in enumerate(nums):
            needed = target - number
            pair_index = index_by_number.get(needed)
            if pair_index is not None:
                return [pair_index, index]

            index_by_number[number] = index

# Время O(n), память O(n)
