class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
            encoded += f"{len(string)}#{string}"
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        j = 0

        while j <= len(s) - 1 and i <= j:
            while s[j] != '#' :
                j += 1

            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            j = j + 1 + length
            i = j
        return res
