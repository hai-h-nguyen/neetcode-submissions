from functools import cmp_to_key
class Solution:

    # n: number of strings, k: max length
    # Time: O(n*klogk)
    # Space: O(n*k)
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(list)

        for s in strs:
            group["".join(sorted(s))].append(s)

        return list(group.values())