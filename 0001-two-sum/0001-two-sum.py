class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mpp = {}

        for i,x in enumerate(nums):
            
            needed = target - x

            if needed in mpp:
                return [mpp[needed],i]

            mpp[x] = i

        