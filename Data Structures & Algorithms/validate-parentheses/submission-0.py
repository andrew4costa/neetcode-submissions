class Solution:
    def isValid(self, s: str) -> bool:
        # holds openers that haven't been closed         
        stack = [] 
        hsh = {")": "(", "}": "{", "]": "["}

        for c in s:
            if c in hsh:
                if stack and stack[-1] == hsh[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False

        

        