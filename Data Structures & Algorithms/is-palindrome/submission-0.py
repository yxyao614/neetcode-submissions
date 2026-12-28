class Solution:
    def isPalindrome(self, s: str) -> bool:
        sNew = ""
        for c in s:
            if c.isalpha():
                sNew += c.lower()
            elif c.isdigit():
                sNew += c
        print(sNew)
        i = 0
        j = len(sNew)-1
        while i < j:
            if sNew[i] != sNew[j]:
                return False
            i += 1
            j -= 1
        return True