class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()

        for number in nums:
            if number in seen:
                return True
            seen.add(number)

        return False

# Время O(n), память O(n).
