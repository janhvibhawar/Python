class Solution:
    def isValid(self, s: str) -> bool:
        """
        Checks if a string of brackets is valid using a stack.
        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        stack = []
        bracket_map = {")": "(", "}": "{", "]": "["}

        for char in s:
            if char in bracket_map:
                # Pop top element if stack isn't empty; otherwise use a dummy value
                top_element = stack.pop() if stack else "#"
                if bracket_map[char] != top_element:
                    return False
            else:
                stack.append(char)

        return not stack


# --- Local Testing ---
if __name__ == "__main__":
    sol = Solution()
    test_cases = ["()", "()[]{}", "(]", "([])", "([)]"]

    for s in test_cases:
        print(f"Input: '{s}' -> Valid: {sol.isValid(s)}")
