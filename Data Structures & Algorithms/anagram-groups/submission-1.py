class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        lst = []
        anagrams = {}
        for i, val in enumerate(strs):
            freq = {}
            for j, val2 in enumerate(val):
                freq[val2] = 1 + freq.get(val2, 0)
            tup = tuple(sorted(freq.items()))
            if anagrams.get(tup, -1) == -1: # single anagram for now
                anagrams[tup] = len(lst)
                lst.append([val])
            else: # append anagram
                lst[anagrams[tup]].append(val)

        return lst
        