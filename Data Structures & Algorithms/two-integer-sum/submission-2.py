class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        other = {}
        for i, val in enumerate(nums):
            diff = target - val;
            if (diff in other):
                return [other.get(diff), i]
            else:
                other[val] = i;

