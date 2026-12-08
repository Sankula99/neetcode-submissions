class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for s in strs:
            sortedstr= ''.join(sorted(s))
            if(sortedstr not in hashmap):
                hashmap[sortedstr]=[]
            hashmap[sortedstr].append(s)
        return list(hashmap.values())