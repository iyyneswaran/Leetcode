from typing import List

def counting_sort(nums: List[int]):
    if not nums:
        return nums

    low = min(nums)
    high = max(nums)

    count = [0] * (high - low + 1)

    for x in nums:
        count[x - low] += 1

    output = []
    for i, frequency in enumerate(count):
        output.extend([i + low] * frequency)

    return output                  