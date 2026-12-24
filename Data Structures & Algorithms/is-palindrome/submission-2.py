import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        norm_s = s.replace(" ", "").replace(",","").\
            replace("'","").replace(":", "").strip(".?,!").lower()
        return norm_s == norm_s[::-1]
        