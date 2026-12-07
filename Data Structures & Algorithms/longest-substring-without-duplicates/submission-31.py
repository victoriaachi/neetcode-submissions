class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1: return len(s)
        l = 0
        r = 0
        max = 0
        window = 0
        start = s[l]
        freq = {}
        while l <= r and r < len(s):
            freq[s[r]] = 1 + freq.get(s[r], 0)
            # print(f"char: {[s[r]]} freq: {freq[s[r]]}")
            # print(f"l: {l} r: {r}")
            window = r - l + 1
            # print(f"window:{window}")
            if freq[s[r]] == 1: # unique
                freq[s[r]] = 1
                
                if window > max:
                    max = window
                r += 1
            elif freq[s[r]] != 1:
                # print("here")
                # print(f"count: {freq[s[r]]}")
                while freq.get(s[r], 0) > 1:
                    
     
                    
                    freq[s[l]] = freq[s[l]] - 1
                    l += 1
                r += 1
                # window = r - l + 1
                # if window > max:
                #     max = window
                    
        return max


# abbc