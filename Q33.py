class Solution:
    def _find_pivot(self, nums: list[int], start: int, end: int) -> int:
        while start < end:
            mid = (start + end) // 2

            if mid < end and nums[mid] > nums[mid + 1]:
                return mid
            elif mid > start and nums[mid] < nums[mid - 1]:
                return mid - 1
            elif nums[start] >= nums[mid]:
                end = mid - 1  
            else:
                start = mid + 1

        return -1

    def _binary_search(self, nums: list[int], target: int, start, end) -> int:
        while start <= end:
            mid = (start + end) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                end = mid - 1
            else:
                start = mid + 1

        return -1

    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        pivot_idx = self._find_pivot(nums, 0, n - 1)

        search_first_half = self._binary_search(nums, target, 0, pivot_idx)
        search_second_half = self._binary_search(nums, target, pivot_idx + 1, n - 1)
        return search_first_half if search_first_half != -1 else search_second_half
