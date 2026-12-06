class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums))]
        freq = {}
        for i, val in enumerate(nums):
            freq[val] = 1 + freq.get(val, 0)
            buckets[freq[val]-1].append(val)
        for i, val in enumerate(buckets):
          
            max = len(buckets)
            if len(buckets[max-1-i]) == k:
                return buckets[max-1-i]
        

            