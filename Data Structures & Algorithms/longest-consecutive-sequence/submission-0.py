class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        new = set(nums)
        longest = 0
        for n in new:
            if (n-1) not in new:
                n_seq = 1
                while (n+1) in new:
                    n+=1
                    n_seq+=1
                longest = max(longest, n_seq)
        return longest


        