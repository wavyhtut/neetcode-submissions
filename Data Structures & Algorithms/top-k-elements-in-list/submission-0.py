class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        sorted_list = sorted(count.items(), key=lambda x: x[1], reverse=True)

        result = []
        for i, l in enumerate(sorted_list):
            if i < k:
                result.append(l[0])
        
        return result
