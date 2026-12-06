class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        lst = defaultdict(list)
        anagrams = {}
        for i, word in enumerate(strs):
            freq = '.'.join(sorted(word))
            lst[freq].append(word)
        return list(lst.values())
            