class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charSet = set(s)
        longest = 0
        for c in charSet:
            r = 0
            count = l = 0
            while r < len(s):
                if s[r] == c:
                    count += 1
                while (r - l + 1) - count > k:
                    if s[l] == c:
                        count -= 1
                    l += 1
                longest = max(longest, r - l + 1)
                r += 1
            
        return longest