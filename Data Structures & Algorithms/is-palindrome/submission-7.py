class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        ---brute force
        clean = "".join(ch.lower() for ch in s if ch.isalnum())
        return clean == clean[::-1]
        """
        # two pointer
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
            while r > l and not s[r].isalnum():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True

        