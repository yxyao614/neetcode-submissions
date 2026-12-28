class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        found = {}
        for string in strs:
            n = "".join(sorted(string))
            if n in found:
                found[n].append(string)
            else:
                found[n] = [string]
        res = []
        for key, value in found.items():
            res.append(value)
        return res