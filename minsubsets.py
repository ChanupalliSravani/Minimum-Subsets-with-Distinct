class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        freq = {}

        for i in arr:
            freq[i] = freq.get(i, 0) + 1

        temp = 0

        for value in freq.values():
            if temp < value:
                temp = value

        return temp
