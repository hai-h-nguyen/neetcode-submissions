from typing import List

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # If there are no intervals, return 0
        if not intervals:
            return 0
        
        # Sort intervals based on the end times
        intervals.sort(key=lambda x: x[1])
        
        # Initialize the count of removed intervals and the end of the last added interval
        ans = 0
        last_end = intervals[0][1]
        
        # Iterate through the sorted intervals starting from the second one
        for i in range(1, len(intervals)):
            # If the current interval starts before the last added interval ends
            if intervals[i][0] < last_end:
                # We have an overlap; increment the count
                ans += 1
            else:
                # No overlap; update the end of the last added interval
                last_end = intervals[i][1]

        return ans
