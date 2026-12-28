class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count = 0
        pos = (-1, -1)
        minL = len(s)+1
        target = defaultdict(int)
        for c in t:
            target[c] += 1
        found = defaultdict(int)
        l, r = 0, 0
        while l < len(s) and s[l] not in target:
            l += 1
        r = l
        while l <= r and r < len(s):
            if s[r] in target:
                found[s[r]] += 1
                if found[s[r]] == target[s[r]]:
                    count += 1
            while count == len(target):
                # print(s[l:r+1])
                if (r-l+1) < minL:
                    minL = r-l+1
                    pos = (l, r)
                    # print(pos)
                if s[l] in found:
                    found[s[l]] -= 1
                    if found[s[l]] < target[s[l]]:
                        count -= 1
                l += 1
            r += 1
        
        if pos[0] == -1:
            return ""
        return s[pos[0]:pos[1]+1]
