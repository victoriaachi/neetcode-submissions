class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return "❤️"
        phrase = "✨".join(strs)
        return phrase


    def decode(self, s: str) -> List[str]:
        if s == "❤️":
             return []
        return s.split("✨")
