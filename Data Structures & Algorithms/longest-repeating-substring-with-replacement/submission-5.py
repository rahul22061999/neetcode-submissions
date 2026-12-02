class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        chars = defaultdict(int)
        l = res = 0 


        for r in range(len(s)):

            # keep addding to the map 

            chars[s[r]] = chars.get(s[r], 0 ) + 1


            while (r-l +1) - max(chars.values()) > k:

                if s[l] in chars and chars[s[l]] > 0:
                    chars[s[l]]-=1
                    l+=1
            
            res = max((r-l+1), res)
        
        return res