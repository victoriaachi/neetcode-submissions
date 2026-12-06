class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        count = 0
        maxcount = 0
        length = len(s)
        i = 0
        start = 0
        for i in range(length):
            if s[i] in seen:
                start = max(start, seen[s[i]] + 1)
                seen[s[i]] = i
                count = max(i - start + 1, count)
            else:
                seen[s[i]] = i
                count = max(i - start + 1, count)
            if (count > maxcount):
                maxcount = count
        return maxcount