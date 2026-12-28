class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        found = set()
        res = 1
        currLen = 1
        l, r = 0, 1
        found.add(s[l])
        while l < r and r < len(s):
            if s[r] not in found:
                currLen += 1
                res = max(res, currLen)
                found.add(s[r])
                print(s[l:r+1])
                r += 1
            else:
                #res = max(res, currLen)
                while s[l] != s[r]:
                    found.remove(s[l])
                    currLen -= 1
                    l += 1
                l += 1
                r += 1
        return res
