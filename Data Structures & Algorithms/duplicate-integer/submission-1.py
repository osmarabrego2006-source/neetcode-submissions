class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dups = {}
        for n in nums:
            if n not in dups:
                dups[n] = 1
            else:
                dups[n] += 1
                return True
        return False