class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = '';
        chars = []
        for i, val in enumerate(s):
            if val.isalnum():
                chars.append(val.lower())
        newstr = ''.join(chars)
        length = len(newstr)
        for i, val in enumerate(newstr):
            if val.lower() != newstr[length - 1 - i].lower():
                return False
        
        return True;