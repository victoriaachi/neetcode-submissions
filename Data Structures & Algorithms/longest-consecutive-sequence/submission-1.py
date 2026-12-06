class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = 0
        count = 0
        seen = set()
        for i in range(len(nums)):
            seen.add(nums[i])
        for i in range(len(nums)):
            if (nums[i] - 1) not in seen:
                current = nums[i]
                length = 0
                while current in seen:
                    current += 1
                    length += 1
                    if length > seq:
                        seq = length
        return seq