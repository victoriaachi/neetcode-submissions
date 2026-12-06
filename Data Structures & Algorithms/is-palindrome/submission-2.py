class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = '';
        for char in s:
            if char.isalnum():
                newstr += char.lower();
        for i in range(int(len(newstr)/2)):
            if newstr[i] != newstr[len(newstr)-1-i]:
                return False;
        return True;