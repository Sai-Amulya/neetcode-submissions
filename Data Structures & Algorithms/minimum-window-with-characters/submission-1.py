class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        countT = {}
        for c in t:
            countT[c] = 1+countT.get(c,0)
        have, need = 0, len(countT)
        res, resLen = [-1,-1], float("infinity")
        l = 0
        window = {}
        for r in range(len(s)):
            window[s[r]] = 1 + window.get(s[r],0)
            if s[r] in countT and countT[s[r]] == window[s[r]]:
                have += 1
            while have == need:
                if (r-l+1) < resLen:
                    resLen = (r-l+1)
                    res = [l,r]
                window[s[l]] -= 1
                if s[l] in countT and countT[s[l]] > window[s[l]]:
                    have -= 1
                l += 1
        return s[res[0]:res[1]+1] if resLen != float("infinity") else ""

        