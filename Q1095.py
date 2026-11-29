# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def _binary_Search(self, mountainArr: 'MountainArray', target: int, left: int, right: int, ascending: bool) -> int:
        while left <= right:
            mid = (left + right) // 2
            value = mountainArr.get(mid)

            if value == target:
                return mid
            
            if ascending:
                if value < target:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if value < target:
                    right = mid - 1
                else:
                    left = mid + 1
            
        return -1

    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()
        left = 0
        right = n - 1

        while left < right:
            mid = (left + right) // 2
            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                left = mid + 1
            else:
                right = mid
        
        peak_idx = left

        ans_idx = self._binary_Search(mountainArr, target, 0, peak_idx, ascending = True)
        if ans_idx != -1:
            return ans_idx
        
        return self._binary_Search(mountainArr, target, peak_idx + 1, n - 1, ascending = False)
    