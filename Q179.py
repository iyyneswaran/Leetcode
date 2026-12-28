from functools import cmp_to_key

class Solution:
    def compare(self, a: str, b: str) -> int:
        if a + b > b + a:
            return -1
        if a + b < b + a:
            return 1
        return 0

    def largestNumber(self, nums: list[int]) -> str:
        nums_str = list(map(str, nums))
        nums_str.sort(key=cmp_to_key(self.compare))
        result = "".join(nums_str)
        return result if result[0] != "0" else "0"k