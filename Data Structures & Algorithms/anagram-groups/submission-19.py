class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap ={}
        for s in strs:
            sortedSTR = ''.join(sorted(s))
            if sortedSTR not in hashmap:
                hashmap[sortedSTR]=[]
            hashmap[sortedSTR].append(s)
        return list(hashmap.values())