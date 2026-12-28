class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1
        while i < j:
            c1 = s[i]
            if not c1.isalnum():
                i += 1
                continue
            c2 = s[j]
            if not c2.isalnum():
                j -= 1
                continue
            if c1.isalpha():
                c1 = c1.lower()
            if c2.isalpha():
                c2 = c2.lower()
            if c1 != c2:
                return False
            i += 1
            j -= 1
        return True