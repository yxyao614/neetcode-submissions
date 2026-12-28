class Solution:
    def isValid(self, s: str) -> bool:
        def isPair(c1, c2):
            if (c1 == '(' and c2 == ')' or
                c1 == '[' and c2 == ']' or
                c1 == '{' and c2 == '}'):
                return True
            return False
        def isOpening(c):
            if c == '[' or c == '(' or c == '{':
                return True
            return False
        def isClosing(c):
            if c == ']' or c == ')' or c == '}':
                return True
            return False
        stack = []
        for c in s:
            if isOpening(c):
                stack.append(c)
            else:
                if stack and isPair(stack[-1], c):
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        return True