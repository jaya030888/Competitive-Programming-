class Solution:
    def countElements(self, nums: list[int]) -> int:

        if(len(nums) < 3):
            return 0

        a = nums.count(min(nums))
        b = nums.count(max(nums))

        x = len(nums) - a - b

        if(x<0):
            return 0

        return x