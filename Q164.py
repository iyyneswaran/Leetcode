class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) <= 1:
            return 0

        low = min(nums)
        high = max(nums)
        if low == high:
            return high - low

        n = len(nums)
        buckets = [[] for _ in range(n)]

        for x in nums:
            index = int((x - low) / (high - low) * n)
            if index == n:
                index = n - 1
            buckets[index].append(x)

        for bucket in buckets:
            for i in range(1, len(bucket)):
                key = bucket[i]
                j = i - 1
                while j >= 0 and bucket[j] > key:
                    bucket[j + 1] = bucket[j]
                    j -= 1
                bucket[j + 1] = key

        sorted_nums = []
        for bucket in buckets:
            sorted_nums.extend(bucket)
        
        maxDiff = sorted_nums[1] - sorted_nums[0]
        for i in range(2, len(sorted_nums)):
            curr_diff = sorted_nums[i] - sorted_nums[i - 1]
            maxDiff = max(curr_diff, maxDiff)
    
        return maxDiff
