
def bucket_sort(nums):
    if len(nums) <= 1:
        return nums

    low = min(nums)
    high = max(nums)

    # All values are equal
    if low == high:
        return nums

    n = len(nums)

    # Create n empty buckets
    buckets = [[] for _ in range(n)]

    # Phase 1: Distribute elements
    for x in nums:
        index = int((x - low) / (high - low) * n)

        # Handle the maximum value
        if index == n:
            index = n - 1

        buckets[index].append(x)

    # Phase 2: Sort each bucket using Insertion Sort
    for bucket in buckets:
        for i in range(1, len(bucket)):
            key = bucket[i]
            j = i - 1

            while j >= 0 and bucket[j] > key:
                bucket[j + 1] = bucket[j]
                j -= 1

            bucket[j + 1] = key

    # Phase 3: Combine all buckets
    result = []

    for bucket in buckets:
        result.extend(bucket)

    return result


nums = [0.42, 0.32, 0.23, 0.52,
        0.25, 0.47, 0.51, 0.36]

print(bucket_sort(nums))
