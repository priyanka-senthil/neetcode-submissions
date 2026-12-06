class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {'(': ')', '[': ']', '{': '}'}

        for char in s:

            if char in mapping:
                stack.append(mapping[char])
            else:
                if not stack:
                    return False

                if char != stack[-1]:
                    return False
            
                stack.pop()
            
        return len(stack) == 0

