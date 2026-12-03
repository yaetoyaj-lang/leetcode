class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        result = []

        for first_index in range(len(nums) - 2):
            first = nums[first_index]
            if first_index > 0 and first == nums[first_index - 1]:
                continue

            left = first_index + 1
            right = len(nums) - 1

            while left < right:
                total = first + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([first, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return result

# Время O(n^2), память O(n)
