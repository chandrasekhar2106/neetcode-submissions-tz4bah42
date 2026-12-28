class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # nums.sort()
        # max_seq = 0
        # count = 0
        # for i in range(1, len(nums)):
        #     if nums[i-1] == nums[i] - 1:
        #         count += 1
        #     max_seq = max(count, max_seq)
        # return max_seq+1 if max_seq else max_seq

        nums = set(nums)
        count = 1
        max_seq = 0
        for num in nums:
            if num - 1 in nums:
                count = 1
                continue
            i = 1
            while (num + i in nums):
                count += 1
                i += 1
            max_seq = max(count, max_seq)
        return max_seq
