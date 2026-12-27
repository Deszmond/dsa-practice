# LeetCode 42: Trapping Rain Water
# Difficulty: Hard
#
# Problem: Calculate the total water trapped between bars of varying heights.
#
# Thought Process:
# Water at any index is determined by the shorter of its two tallest boundaries.
# Water[i] = min(leftMax, rightMax) - height[i]
#
# Instead of calculating both boundaries for every index, maintain two running
# maximums and process the side with the smaller maximum.
#
# Pattern: Two Pointers / Running Maximums
# Time Complexity: O(n) - each iteration moves one pointer inward.
# Space Complexity: O(1) - only a fixed number of variables are maintained.
#
# Key Insight:
# We do not need to know the exact maximum on the opposite side.
# We only need to know that a sufficiently tall boundary exists.

from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:

        # An empty elevation map cannot trap water.
        if not height:
            return 0

        l = 0
        r = len(height) - 1

        # Tallest boundaries encountered from each direction.
        # These retain information about previously visited bars.
        leftMax = height[l]
        rightMax = height[r]

        res = 0

        # Continue until both pointers meet.
        while l < r:

            # LEFT SIDE:
            # The known left maximum is smaller than the known right maximum.
            # A sufficiently tall right boundary is therefore guaranteed.
            if leftMax < rightMax:
                l += 1

                # Update BEFORE calculating water.
                # If the current bar is taller, it becomes the new maximum.
                # This guarantees leftMax >= height[l], preventing negatives.
                leftMax = max(leftMax, height[l])

                # A shorter bar traps water.
                # A new maximum traps zero water above itself.
                res += leftMax - height[l]

            # RIGHT SIDE:
            # The right maximum is smaller than or equal to the left maximum.
            # Apply the same reasoning from the opposite direction.
            else:
                r -= 1

                # Preserve the tallest boundary encountered from the right.
                rightMax = max(rightMax, height[r])

                # Calculate water above the current right bar.
                res += rightMax - height[r]

        return res