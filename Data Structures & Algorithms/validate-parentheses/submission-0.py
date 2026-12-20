class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {
            '(': ')', 
            '{': '}', 
            '[': ']'
        }
        for c in s:
            if c == ')' or c == '}' or c == ']':
                if len(stack) == 0:
                    return False
                
                if brackets[stack[-1]] == c:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return len(stack) == 0