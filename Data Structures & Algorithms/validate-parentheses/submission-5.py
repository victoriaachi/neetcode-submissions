class Solution:
    def isValid(self, s: str) -> bool:
        left = {"(" : 1, "{": 2, "[": 3}
        right = {")": 1, "}": 2, "]": 3}
        seen = []
        for i, val in enumerate(s):
            if val in left:
                seen.append(val)
            elif val in right:
                if len(seen) == 0: return False
                elif right[val] != left[seen[-1]]:
                    return False
                else:
                    seen.pop()
        return len(seen) == 0;