class Solution(object):
    def generate(self, numRows):
        triangle = []
        previous = []

        while len(triangle) < numRows:
            row = [1] * (len(previous) + 1)
            index = 1
            while index < len(previous):
                row[index] = previous[index - 1] + previous[index]
                index += 1
            triangle.append(row)
            previous = row

        return triangle

# Время O(r^2), r - кол-во строк, память O(1)
