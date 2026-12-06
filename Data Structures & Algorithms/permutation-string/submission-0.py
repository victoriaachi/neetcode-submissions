class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if (len(s1) > len(s2)):
            return False
        freq_s1 = [0]*26
        freq_s2 = [0]*26
        length1 = len(s1)
        length2 = len(s2)
        perm = False
        for i in range(length1):
            ch1 = s1[i]
            freq_s1[ord(ch1) - ord('a')] += 1
            freq_s2[ord(s2[i]) - ord('a')] += 1
        
        for i in range(length2):
            if freq_s2 == freq_s1:
                return True
            elif i + length1 >= length2:
                return False
            else:
                first_ch = s2[i]
                new_ch = s2[i + length1]
                freq_s2[ord(first_ch) - ord('a')] -= 1
                freq_s2[ord(new_ch) - ord('a')] += 1

            



        