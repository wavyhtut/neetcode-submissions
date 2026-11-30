class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
    
        char_dict = {}
        for c in s:
            char_dict[c] = char_dict.get(c, 0) + 1
        for c in t:
            if char_dict.get(c, 0) == 0:
                return False
            else:
                char_dict[c] = char_dict.get(c, 0) - 1
        
        return all(c == 0 for c in char_dict.values())
        