class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter

        tmp = Counter(nums)
        bucket = [[] for _ in range(len(nums)+1)]
        for key,value in tmp.items():
            bucket[value].append(key)
        #print(bucket)
    
        result = []        
        for i in range(len(bucket)-1,-1,-1):
            if bucket[i]:
                for num in bucket[i]:
                    result.append(num)
            if len(result) == k:
                return result