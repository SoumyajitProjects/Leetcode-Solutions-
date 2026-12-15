class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Set a result and counter
        res, count = 0, 0 
        # iterate through the array 
        for n in nums:
            # if n = 0, set count back to 0, set res to be max of 1's so far and the count
            if n == 0:
                res = max(res, count)
                count = 0
            # If the n = 1 then update count by 1
            else:
                count += 1
        # At the end we just return the max of res and count
        return max(res, count)