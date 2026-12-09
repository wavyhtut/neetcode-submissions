class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        count_list = [[] for _ in range(len(nums) + 1)]

        for key, value in count.items():
            count_list[value].append(key)
        
        result = []

        for i in reversed(count_list):
            if k == 0:
                break
            for j in i:
                if k > 0 and j != None:
                    result.append(j)
                    k -= 1
                if k == 0:
                    break
        
        return result

