from collections import defaultdict


class Solution(object):
    def groupAnagrams(self, strs):
        groups = defaultdict(list)
        first_letter = ord("a")

        for word in strs:
            counts = [0] * 26
            for letter in word:
                counts[ord(letter) - first_letter] += 1

            groups[tuple(counts)].append(word)

        return list(groups.values())

# Время O(L + n), память O(g)
# L - кол-во букв, n - слов, g - групп
