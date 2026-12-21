class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq= {}
        for i,n in enumerate(nums):
            if target - n in freq:
                return [freq[target-n],i]
            freq[n]= i
        return []