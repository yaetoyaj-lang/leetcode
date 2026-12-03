from collections import Counter, defaultdict


class Solution(object):
    def topKFrequent(self, nums, k):
        counts = Counter(nums)
        by_frequency = defaultdict(list)
        for number, frequency in counts.items():
            by_frequency[frequency].append(number)

        result = []
        for frequency in range(max(counts.values()), 0, -1):
            result.extend(by_frequency.get(frequency, ()))
            if len(result) == k:
                break

        return result

# Время O(n), память O(n)
