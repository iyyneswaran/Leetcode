class Solution:
    def relativeSortArray(self, arr1: list[int], arr2: list[int]) -> list[int]:
        count = [0] * 1001
        for x in arr1:
            count [x] += 1
        
        res = []
        for x in arr2:
            res.extend([x] * count[x])
            count [x] = 0
        
        for x in range(1001):
            if count[x]:
                res.extend([x] * count[x])
        
        return res