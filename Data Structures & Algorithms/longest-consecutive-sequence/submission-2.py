class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        final_nums = set(nums)
        longest = 0
        
        for num in final_nums:
            length = 1
            if num - 1 not in final_nums:
                while (num + length) in final_nums:
                    length += 1
            longest = max(longest, length)

        return longest
