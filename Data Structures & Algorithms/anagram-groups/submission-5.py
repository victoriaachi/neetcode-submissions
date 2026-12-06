class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for s in strs:
            freq = {}
            for c in s:
                freq[c] = 1 + freq.get(c, 0)
            d[tuple(sorted(freq.items()))].append(s)
        return list(d.values())