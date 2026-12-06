class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        buckets = [[] for i in range(len(nums))]
        for i, val in enumerate(nums):
            
            frequency = 1 + freq.get(val, 0)
            freq[val] = 1 + freq.get(val, 0)
   

            if len(buckets[frequency-1]) == 0:
                buckets[frequency-1] = [val]
            else:
                buckets[frequency-1].append(val)

        for i, val in enumerate(buckets):
            if (len(val)) == k:
                return val


      