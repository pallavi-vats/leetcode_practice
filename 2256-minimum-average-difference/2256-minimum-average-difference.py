class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        prefix = 0
        minimum = float('inf')
        result = 0
        n = len(nums)

        for i in range(n):
            prefix += nums[i]

            left = prefix // (i + 1)
            right = (total - prefix) // (n - i - 1) if i < n - 1 else 0

            diff = abs(left - right)

            if diff < minimum:
                minimum = diff
                result = i

        return result