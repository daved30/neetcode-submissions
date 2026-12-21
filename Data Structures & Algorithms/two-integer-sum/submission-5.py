class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}
        for i in range(len(nums)):
            num = nums[i]
            diff = target - num
            if diff in count.keys():
                return [count[diff], i]
            count[num] = i
        return [0, 0]