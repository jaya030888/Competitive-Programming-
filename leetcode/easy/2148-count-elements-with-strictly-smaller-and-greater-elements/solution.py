class Solution:
    def countElements(self, nums: list[int]) -> int:

        a = nums.count(min(nums))
        b = nums.count(max(nums))

        return len(nums) - a - b