
class Solution:
    def lengthOfLongestSubstring(self, s):
        left = 0
        res = 0
        seen = {}  # char → last index seen

        for right in range(len(s)):
            # If char seen AND its last position is in current window
            if s[right] in seen and seen[s[right]] >= left:
                left = seen[s[right]] + 1  # Jump left past duplicate
            
            seen[s[right]] = right  # Update last seen index
            res = max(res, right - left + 1)

        return res
if __name__ == "__main__":
    s = input("Enter a string: ")
    solution = Solution()
    print(solution.lengthOfLongestSubstring(s))  # Output: 3
