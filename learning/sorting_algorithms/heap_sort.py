class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # Phase 1: Build a Max Heap
        self.build_max_heap(nums)

        # Phase 2: Extract maximum elements
        for i in range(n - 1, 0, -1):

            # Move the maximum element to the end
            nums[0], nums[i] = nums[i], nums[0]

            # Restore Max Heap property
            self.heapify(nums, i, 0)

        return nums

    def build_max_heap(self, nums):
        n = len(nums)

        # Start from the last non-leaf node
        for i in range(n // 2 - 1, -1, -1):
            self.heapify(nums, n, i)

    def heapify(self, nums, n, i):
        largest = i

        left = 2 * i + 1
        right = 2 * i + 2

        # Compare with left child
        if left < n and nums[left] > nums[largest]:
            largest = left

        # Compare with right child
        if right < n and nums[right] > nums[largest]:
            largest = right

        # Restore heap property
        if largest != i:
            nums[i], nums[largest] = nums[largest], nums[i]

            self.heapify(nums, n, largest)
