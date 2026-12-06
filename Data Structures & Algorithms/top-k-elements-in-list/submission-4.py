class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums) + 1)]
        seen = {}
        seen2 = set()
        for i, val in enumerate(nums):
            seen[val] = 1 + seen.get(val, 0)
        
        for i, val in enumerate(nums):
            freq = seen[val]

            if val not in seen2:
                seen2.add(val)
                buckets[freq].append(val)
        
        lst = []
        count = 0
        for i in range(len(buckets)):
            index = len(buckets) - 1 - i
            if (buckets[index] != [] and count < k):
                for j in buckets[index]:
                    if count < k:
                        lst.append(j)
                        count += 1
        return lst;
