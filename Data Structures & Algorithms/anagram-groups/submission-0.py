class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        book = defaultdict(list)

        for str_ in strs:
            book[tuple(sorted(str_))].append(str_)
        
        res = []
        for key, val in book.items():
            res.append(val)
        
        return res
