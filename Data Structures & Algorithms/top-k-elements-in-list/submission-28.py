class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        count = 0 
        for n in nums:
            if n in hashmap:
                hashmap[n]+=1
            else:
                hashmap[n] =1
        sorted_hashmap = sorted(hashmap.items(),key = lambda x:x[1], reverse = True)
        result = []
        for i in range(k):
            result.append(sorted_hashmap[i][0])
        return result