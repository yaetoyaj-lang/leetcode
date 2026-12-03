class Solution(object):
    def removeElement(self, nums, val):
        index = 0
        end = len(nums)

        while index < end:
            if nums[index] == val:
                end -= 1
                nums[index] = nums[end]
            else:
                index += 1

        return end

# Время O(n), память O(1)
