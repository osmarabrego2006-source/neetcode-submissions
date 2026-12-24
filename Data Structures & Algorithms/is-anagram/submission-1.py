class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_format = sorted(s)
        t_format = sorted(t)
        return s_format == t_format