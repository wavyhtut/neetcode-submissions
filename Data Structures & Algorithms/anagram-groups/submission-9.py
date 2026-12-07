class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for x in strs:
            count_list = [0] * 26
            for c in x:
                value = ord(c) - ord('a')
                count_list[value] += 1

            count_tuple = tuple(count_list)
            result.setdefault(count_tuple,[]).append(x)
        
        return list(result.values())
