class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        arr1 = []
        arr2 = []
        i = 1
        for num in nums:
            if i == 1:
                arr1.append(num)
                i += 1
            elif i == 2:
                arr2.append(num)
                i += 1
            else:
                if arr1[-1] > arr2[-1]:
                    arr1.append(num)
                else:
                    arr2.append(num)
        
        return arr1 + arr2

