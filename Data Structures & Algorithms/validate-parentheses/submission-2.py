class Solution:
    def isValid(self, s: str) -> bool:
        left = {'{': 1, '(': 2, '[': 3}
        right = {'}': 1, ')': 2, ']': 3}
        brackets = []
        for i, val in enumerate(s):
            if val in left:
                brackets.append(val);
            elif val in right:
                index_right = right[val];
                if (brackets == []):
                    return False
                index_left = left[brackets[-1]]
                if (index_right == index_left):
                    brackets.pop()
                else:
                    return False
        return brackets == []