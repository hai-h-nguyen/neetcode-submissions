class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda x: x[0])

        stack = [intervals[0]]
        for i in range(1, len(intervals)):
            top = stack[-1]

            if top[1] >= intervals[i][0]:
                new_end = max(top[1], intervals[i][1])
                new_start = min(top[0], intervals[i][0])
                stack.pop()
                stack.append([new_start, new_end])
            else:
                stack.append(intervals[i])
        return stack