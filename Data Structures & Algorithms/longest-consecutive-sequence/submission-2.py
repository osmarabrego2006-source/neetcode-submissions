class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        longest = 0
        seen = set()
        for num in nums:
            seen.add(num)
        for item in seen:
            length = 1
            if item - 1 not in seen:
                while item + length in seen:
                    length += 1
            longest = max(length, longest)
        return longest
