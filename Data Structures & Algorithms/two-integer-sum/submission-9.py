class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, val in enumerate(nums):
            diff = target - val
            print(i)
            print(diff)
            if diff in seen:
                print(seen)
                return [seen[diff], i]
            else:
                seen[val] = i