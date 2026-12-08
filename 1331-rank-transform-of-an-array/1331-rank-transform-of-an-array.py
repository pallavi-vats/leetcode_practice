class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        rank = {}

        for i, num in enumerate(sorted(set(arr))):
            rank[num] = i + 1

        return [rank[num] for num in arr]