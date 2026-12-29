class Solution:
    def deleteAndEarn(self, nums):
        # Combine the points earned by choosing each distinct number.
        points = [0] * 10001

        for num in nums:
            points[num] += num

        # Choosing value x prevents choosing x - 1 and x + 1.
        # This is the same decision pattern as House Robber.
        prev = 0
        curr = 0

        for value in points:
            new_curr = max(curr, prev + value)
            prev = curr
            curr = new_curr

        return curr
