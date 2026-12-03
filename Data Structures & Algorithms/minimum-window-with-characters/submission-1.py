class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == '':
            return ''
        freq_t = {}
        window = {}
        for c in t:
            freq_t[c] = freq_t.get(c, 0) + 1
        covered, needed = 0, len(freq_t)
        l = 0
        res = [-1, -1]
        resLen = float('infinity')
        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c, 0) + 1
            if c in freq_t and window[c] == freq_t[c]:
                covered += 1
            # fullfill the requirement, see if the window can shrink to minimize the size of the subtring of s
            while covered == needed:
                # update the mini length first
                if (r - l + 1) < resLen:
                    resLen = r - l + 1
                    res = [l, r]
                
                window[s[l]] -= 1
                if s[l] in freq_t and window[s[l]] < freq_t[s[l]]:
                    covered -= 1
                l += 1
        return s[res[0]:res[1]+1] if resLen < float('infinity') else ''
                

        