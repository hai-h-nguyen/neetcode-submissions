class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # TC: O(len(s1) + len(s2))
        # SC: O(1)
        s1_counter = Counter(s1)

        have, need = 0, len(s1_counter)

        n = len(s1)

        freq_counter = {}
        left = 0
        for right, char in enumerate(s2):
            freq_counter[char] = freq_counter.get(char, 0) + 1

            if right - left + 1 > n:
                char_left = s2[left]
                # we only decrease have when this condition
                # is previously satisfied
                if char_left in s1_counter and freq_counter[char_left] == s1_counter[char_left]:
                    have -= 1
                freq_counter[char_left] -= 1
                left += 1

            if char in s1_counter and freq_counter[char] == s1_counter[char]:
                have += 1
            
            if have == need and right - left + 1 == n:
                return True

        return False