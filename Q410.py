class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        start = max(nums)
        end = sum(nums)
        if k == 1:
            return end
        if k == len(nums):
            return start

        while start < end:
            mid = start + (end - start) // 2
            pieces = 1
            curr_sum = 0

            for num in nums:
                if curr_sum + num > mid:
                    pieces += 1
                    if pieces > k:
                        break
                    curr_sum = num
                else:
                    curr_sum += num
            
            if pieces <= k:
                end = mid
            else:
                start = mid + 1
            
        return start


# or 
class Solution:
    def _binary_search(self, nums: list[int], start: int, end: int, k: int) -> int:
        while start < end:
            mid = start + (end - start) // 2
            pieces = 1
            curr_sum = 0

            for num in nums:
                if curr_sum + num > mid:
                    pieces += 1
                    if pieces > k:
                        break
                    curr_sum = num
                else:
                    curr_sum += num
            
            if pieces <= k:
                end = mid
            else:
                start = mid + 1
            
        return start

    def splitArray(self, nums: list[int], k: int) -> int:
        start = max(nums)
        end = sum(nums)
        if k == 1:
            return end
        if k == len(nums):
            return start

        return self._binary_search(nums, start, end, k)