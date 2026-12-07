class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        

        l = 0
        seen = {}
        freq = 0

        longest = 0

        for r in range(len(s)):
            seen[s[r]] = seen.get(s[r], 0) +1
            freq = max(freq, seen.get(s[r]))
            while (r-l+1) - freq > k:
                seen[s[l]] = seen.get(s[l], 0) -1
                l += 1

            longest = max(longest, r-l+1)

        return longest