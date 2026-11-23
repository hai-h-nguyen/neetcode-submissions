class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x: x[1]-x[0] + 1)

        ans = [-1]*len(queries)
        for i in range(len(queries)):
            for interval in intervals:
                if interval[0] <= queries[i] <= interval[1]:
                    ans[i] = (interval[1] - interval[0] + 1)
                    break

        return ans