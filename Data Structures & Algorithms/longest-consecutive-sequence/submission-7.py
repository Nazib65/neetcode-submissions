class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        bucket=set(nums)

        for num in bucket:
            if (num-1) not in bucket:
                length=1
                while (num+length) in bucket:
                    length+=1
                longest=max(length, longest)
        return longest

