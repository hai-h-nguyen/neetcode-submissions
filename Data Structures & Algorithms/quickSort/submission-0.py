# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        
        return self.quick_sort(pairs, 0, len(pairs) - 1)

    
    def quick_sort(self, arr, s, e):
        if e - s + 1 <= 1:
            return arr
        pivot = arr[e].key

        left = s

        for i in range(s, e):
            if arr[i].key < pivot:
                # swap left and [i]
                arr[left], arr[i] = arr[i], arr[left]
                left += 1
        
        # swap pivot with left
        arr[e], arr[left] = arr[left], arr[e]

        self.quick_sort(arr, s, left - 1)
        self.quick_sort(arr, left + 1, e)

        return arr