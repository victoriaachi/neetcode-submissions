class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = ''.join(ch.lower() for ch in s if ch.isalnum())
        for i in range(len(result)):
            if result[i] != result[len(result) - 1 - i]:
                return False
        return True;