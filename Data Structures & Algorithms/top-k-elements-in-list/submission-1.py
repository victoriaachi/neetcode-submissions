class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i, val in enumerate(nums):
            freq[val] = 1 + freq.get(val, 0);
        buckets = [[] for i in range(len(nums) + 1)]
        for key, val in freq.items():
            count = val
            buckets[count].append(key);
        lst = []
        count = 1;
        length = len(buckets)
        for i in range(length):
            freq = len(buckets[length - 1 - i])
            if freq != 0 and count <= k:
                for j in range(freq):
                    lst.append(buckets[length - 1 -i][j])
                count += freq
        return lst;
            

