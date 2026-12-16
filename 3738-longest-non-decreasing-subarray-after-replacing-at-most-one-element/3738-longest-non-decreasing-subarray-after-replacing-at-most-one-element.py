
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        prevSubarrayLen = 0
        i = 0

        result = 1

        while i < n:
            j = i

            while j + 1 < n and nums[j] <= nums[j + 1]:
                j += 1

            length = j - i + 1

            # Case 1: Increase by +1
            result = max(result, min(length + 1, n))

            # Case 2: Explore merging
            if i >= 2:
                changeLeft = nums[i - 2] <= nums[i]

                changeCurr = (
                    i + 1 < n and nums[i - 1] <= nums[i + 1]
                )

                if changeLeft or changeCurr:
                    result = max(result, prevSubarrayLen + length)

            prevSubarrayLen = length
            i = j + 1

        return result
