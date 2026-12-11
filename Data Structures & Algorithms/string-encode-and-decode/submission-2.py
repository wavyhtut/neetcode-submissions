class Solution:

    def encode(self, strs: List[str]) -> str:
        string_list = []
        for word in strs:
            length = len(word)
            string_list.append(f"{length}#{word}") 
        
        return "".join(string_list)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        length = str()
        while i < len(s):
            c = s[i]
            if c != "#":
                length += c
                i += 1
            else:
                length = int(length)
                result.append(s[i+1:i+length+1])
                i += length + 1
                length = ""

        return result