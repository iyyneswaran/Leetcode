# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
# class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()

        # 1. Find peak index
        left, right = 0, n - 1
        while left < right:
            mid = (left + right) // 2
            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                left = mid + 1
            else:
                right = mid
        peak = left

        # 2. Binary search ascending left side (0 .. peak)
        idx = self._binary_search(mountainArr, target, 0, peak, ascending=True)
        if idx != -1:
            return idx

        # 3. Binary search descending right side (peak + 1 .. n - 1)
        return self._binary_search(mountainArr, target, peak + 1, n - 1, ascending=False)

    def _binary_search(
        self, mountainArr: 'MountainArray', target: int, left: int, right: int, ascending: bool
    ) -> int:
        while left <= right:
            mid = (left + right) // 2
            val = mountainArr.get(mid)
            if val == target:
                return mid
            if ascending:
                if val < target:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if val > target:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1