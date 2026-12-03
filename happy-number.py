def _digit_square_sum(number):
    total = 0
    while number > 0:
        number, digit = divmod(number, 10)
        total += digit * digit
    return total


class Solution(object):
    def isHappy(self, n):
        seen = set()

        while n != 1 and n not in seen:
            seen.add(n)
            n = _digit_square_sum(n)

        return n == 1

# Время O(log n), память O(log n)
