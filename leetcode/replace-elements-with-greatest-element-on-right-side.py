class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        ans = [0] * n          # a separate list for the answers, same length as arr
        rightMax = -1          # greatest value to the right; nothing is right of the last element

        # Walk from the last index down to 0.
        # range(n - 1, -1, -1): start at n - 1, step -1, stop BEFORE -1 (so 0 is included)
        for i in range(n - 1, -1, -1):
            ans[i] = rightMax                  # answer for i = the max of everything to its right
            rightMax = max(arr[i], rightMax)   # include arr[i] for the elements further left

        return ans