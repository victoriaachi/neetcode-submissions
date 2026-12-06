class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = '';
        chars = []
        for i, val in enumerate(s):
            if val.isalnum():
                chars.append(val.lower())
        newstr = ''.join(chars)
        return newstr == newstr[::-1];