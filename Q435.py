class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda interval: interval[1])
        need = 0
        end = float("-inf")
        for s, e in intervals:
            if s >= end:
                need += 1
                end = e
            
        return len(intervals) - need
