class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = r = 0
        curLength = 0
        maxLength = 0
        visited = set()
        if not s:
            return maxLength
        for r in range(len(s)):
            while s[r] in visited:
                visited.remove(s[l])
                curLength -= 1
                l += 1
            visited.add(s[r])
            curLength += 1
            maxLength = max(maxLength, curLength)
        return maxLength