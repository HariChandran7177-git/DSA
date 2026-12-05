class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for x in nums:
            freq[x]=freq.get(x,0)+1

        bucket = [[] for _ in range(len(nums)+1)]

        for num,count in freq.items():
            bucket[count].append(num)
        
        res = []

        for i in range(len(nums),0,-1):
            for x in bucket[i]:
                res.append(x)
                k = k -1
                if k == 0:
                    return res
        return res

        
        