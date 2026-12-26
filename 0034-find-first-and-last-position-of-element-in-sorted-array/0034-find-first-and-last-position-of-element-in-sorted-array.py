class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def binarySearch(findFirst):
            left = 0
            right = len(nums) - 1
            index = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] < target:
                    left = mid + 1

                elif nums[mid] > target:
                    right = mid - 1

                else:
                    index = mid

                    if findFirst:
                        right = mid - 1
                    else:
                        left = mid + 1

            return index

        first = binarySearch(True)
        last = binarySearch(False)

        return [first, last]