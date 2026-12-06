class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = '';
        for i, val in enumerate(s):
            if val.isalnum():   
                newstr += val
        
        length = len(newstr)
        for i, val in enumerate(newstr):
            if val.lower() != newstr[length - 1 - i].lower():
                return False
        
        return True;