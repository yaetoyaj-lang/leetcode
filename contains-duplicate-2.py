class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        if k == 0:
            return False

        window = set()

        for index, number in enumerate(nums):
            if number in window:
                return True

            window.add(number)
            if index >= k:
                window.remove(nums[index - k])

        return False

# Время O(n), память O(min(n, k))
