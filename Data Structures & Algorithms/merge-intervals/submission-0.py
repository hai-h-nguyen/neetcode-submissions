class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        stack = []

        for interval in intervals:
            if stack and stack[-1][1] >= interval[0]:
                new_start = min(interval[0], stack[-1][0])
                new_end = max(interval[1], stack[-1][1])
                stack.pop()
                print(new_start, new_end)
                stack.append([new_start, new_end])
            else:
                stack.append(interval)
        return stack