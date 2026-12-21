class Solution:
    def isPalindrome(self, s: str) -> bool:
        #move across the string from the start and end 
        #check whether it matches
        #eliminate non alphanum
        left = 0 
        n = len(s)
        right = n-1
        while left<right:
            while left<right and not s[left].isalnum():
                left+=1
            while left<right and not s[right].isalnum():
                right-=1
            if(s[left].lower()!=s[right].lower()):
                return False
            left+=1
            right-=1
        return True