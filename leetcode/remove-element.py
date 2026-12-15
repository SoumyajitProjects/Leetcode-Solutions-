class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # k = the "write" pointer: the next slot where a kept value goes.
        # It's also a running count of how many values we've kept.
        k = 0

        # i = the "read" pointer: it visits every element exactly once.
        for i in range(len(nums)):

            # Only keep values that are NOT the one we're removing.
            if nums[i] != val:
                # Copy the kept value into the next free "keep" slot.
                nums[k] = nums[i]
                # Move the write pointer forward for the next kept value.
                k += 1

            # If nums[i] == val, do nothing: i moves on, k stays put,
            # so that slot will later be overwritten by a kept value.

        # The first k slots now hold every value that isn't val.
        # Whatever is left in nums[k:] doesn't matter.
        return k