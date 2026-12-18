class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap= {}
        list1 =[]
        for n in nums:
            if n in hashmap:
                hashmap[n] +=1
            else:
                hashmap[n]=1
            
        sorted_hashmap = sorted(hashmap.items(),key = lambda x:x[1],reverse = True)
        for i in range(k):
            list1.append(sorted_hashmap[i][0])
        return list1
            