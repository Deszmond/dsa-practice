# LeetCode 219: Contains Duplicate II (Easy)
#
# Problem: Determine whether two identical values exist at different
# indices whose distance is at most k.
#
# Thought Process:
# Store each number and its most recently encountered index in a hashmap.
# If a duplicate is found, calculate the distance between its indices.
#
# Pattern: Hashing / Index Tracking
# Time Complexity: O(n) average — one traversal with O(1) average lookups.
# Space Complexity: O(n) — in the worst case, every number is unique.
#
# Key Insight: Only the most recent occurrence needs to be stored,
# because it will always be closest to the next occurrence.

from typing import List

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        # Maps each number to its most recently seen index
        seen = {}

        for i, num in enumerate(nums):

            # Check whether the number has appeared before
            if num in seen:

                # Calculate the distance between the two indices
                if abs(seen[num] - i) <= k:
                    return True

            # Store or overwrite the index with the latest occurrence
            seen[num] = i

        # No duplicate satisfies the distance constraint
        return False