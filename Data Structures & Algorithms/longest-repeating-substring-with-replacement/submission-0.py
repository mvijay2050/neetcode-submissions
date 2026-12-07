class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0
        seen = {}
        longest = 0
        for r in range(len(s)):
            seen[s[r]] = seen.get(s[r],0) +1
            
            current_longest = max(seen.values())


            while (r - l +1 - current_longest) > k:
                seen[s[l]] = seen.get(s[l], 0) -1
                l += 1


            longest = max(longest, r - l +1)

        return longest