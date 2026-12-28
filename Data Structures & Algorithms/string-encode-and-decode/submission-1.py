class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s))
            res += "@"
            res += s
        return res

    def decode(self, s: str) -> List[str]:
        ptr = 0
        res = []
        while ptr < len(s):
            start = ptr
            while s[ptr] != "@":
                ptr += 1
            length = int(s[start:ptr])
            res.append(s[(ptr+1):(ptr+1+length)])
            ptr = ptr+1+length
        return res