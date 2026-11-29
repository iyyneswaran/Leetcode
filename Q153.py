# Original Answer: O(log n) => Find the pivot_idx and return the nums[pivot_idx + 1]
class Solution:
    def findMin(self, nums: list[int]) -> int:
        start = 0
        end = len(nums) - 1
        while start < end:
            mid = (start + end) // 2

            if mid < end and nums[mid] > nums[mid + 1]:
                return nums[mid + 1]
            elif mid > start and nums[mid] < nums[mid - 1]:
                return nums[mid]
            elif nums[start] >= nums[mid]:
                end = mid - 1  
            else:
                start = mid + 1

        return nums[0]


# Cheat haha [Dont try in interviews otherwise interviewer will kick your a## for sure] 
class Solution:
    def findMin(self, nums: list[int]) -> int:
        return min(nums)