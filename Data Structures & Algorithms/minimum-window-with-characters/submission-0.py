class Solution:
    def minWindow(self, s: str, t: str) -> str:

        countT = {}

        for ch in t:
            countT[ch] = countT.get(ch, 0) + 1

        need = len(countT)
        have = 0

        minLen = float('inf')
        res = [-1,-1]

        l = 0

        window = {}
        resLen = float('inf')
        for r in range(len(s)):

            c = s[r]
            window[c] = window.get(c,0) + 1
            if c in t and window[c] == countT[c]:
                have += 1

            while have == need:
                if(r-l+1) < resLen:
                    res = [l,r]
                    resLen = r-l+1

                window[s[l]] -=1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1

        l,r = res

        return s[l:r+1] if resLen != float('inf') else ""


            

            
        