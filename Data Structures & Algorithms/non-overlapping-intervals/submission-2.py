class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        ans = 0
        intervals.sort(key=lambda x: x[0])
        stack = [intervals[0]]
        print(intervals)
        for i in range(1, len(intervals)):
            top = stack[-1]

            if top[1] > intervals[i][0]:
                ans += 1
                if top[1] < intervals[i][1]:
                    continue
                elif top[1] == intervals[i][1]:
                    if top[0] <= intervals[i][0]:
                        continue
                    else:
                        stack.pop()
                        stack.append(intervals[i])
                else:
                    stack.pop()
                    stack.append(intervals[i])
            else:
                stack.append(intervals[i])
        print(stack)
        return ans
        