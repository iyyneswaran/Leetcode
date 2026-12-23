# Merge sort 
class Solution:
    def merge(self, left: list[int], right: list[int]):
        out = []
        i, j = 0, 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                out.append(left[i])
                i += 1
            else:
                out.append(right[j])
                j += 1
        
        out.extend(left[i:])
        out.extend(right[j:])

        return out

    def sortArray(self, nums: list[int]) -> list[int]:
        if len(nums) <= 1:
            return nums
        
        mid = len(nums) // 2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        return self.merge(left, right)

# Heap sort 
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        self.build_max_heap(nums)
        for i in range(n - 1, 0, -1):
            nums[0], nums[i] = nums[i], nums[0]
            self.heapify(nums, i, 0)

        return nums

    def build_max_heap(self, nums: list[int]):
        n = len(nums)
        for i in range(n // 2 - 1, -1, -1):
            self.heapify(nums, n, i)

    def heapify(self, nums: list[int], n: int, i: int):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and nums[left] > nums[largest]:
            largest = left

        if right < n and nums[right] > nums[largest]:
            largest = right

        if largest != i:
            nums[i], nums[largest] = nums[largest], nums[i]

            self.heapify(nums, n, largest)


# Quick sort 
import random

class Solution:
    def _quick_sort(self, nums: list[int], low: int, high: int) -> None:
        if low >= high:
            return

        pivot_idx = random.randint(low, high)
        pivot = nums[pivot_idx]

        lt, i, gt = low, low, high
        while i <= gt:
            if nums[i] < pivot:
                nums[lt], nums[i] = nums[i], nums[lt]
                lt += 1
                i += 1
            elif nums[i] > pivot:
                nums[i], nums[gt] = nums[gt], nums[i]
                gt -= 1
            else:
                i += 1

        self._quick_sort(nums, low, lt - 1)
        self._quick_sort(nums, gt + 1, high)

    def sortArray(self, nums: list[int]) -> list[int]:
        self._quick_sort(nums, 0, len(nums) - 1)
        return nums