# LeetCode 20: Valid Parentheses (Easy)
# Problem: Check that brackets match in both type and closing order.
# Thought Process: Each closer must match the most recent unmatched opener.
# Pattern: Stack / LIFO
# Time Complexity: O(n), where n = len(s); process each character once.
# Space Complexity: O(n) auxiliary space for unmatched opening brackets.
# Key Insight: The stack stores unmatched openers in their opening order.

class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        close_to_open = {"]": "[", "}": "{", ")": "("}

        for c in s:
            # Dictionary membership checks keys, so this identifies a closer.
            if c in close_to_open:
                # Check nonempty first: 'and' skips indexing an empty stack.
                # The top must be the opener required by this closing bracket.
                if stack and stack[-1] == close_to_open[c]:
                    stack.pop()  # This opener is now matched.
                else:
                    # A missing opener or incorrect nesting invalidates the string.
                    return False

            else:
                # The input contains only brackets, so this must be an opener.
                stack.append(c)

        # Any remaining opener is unclosed; an empty stack makes this True.
        return not stack