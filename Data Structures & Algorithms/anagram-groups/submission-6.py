class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        template = [0] * 26
        result = {}
        for x in strs:
            count_list = template.copy()
            for c in x:
                value = ord(c) - ord('a')
                count_list[value] += 1
            count_tuple = tuple(count_list)
            if result.get(count_tuple, 0) == 0:
                result.setdefault(count_tuple,[]).append(x)
            else:
                result[count_tuple].append(x)
        
        return list(result.values())
