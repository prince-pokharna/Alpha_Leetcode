class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        res = ""

        for i in range(len(s)):
            for j in range(i + 1 , len(s) + 1):
                sub  = s[i:j]
                seen = set(sub)

                nice = True
                for ch in sub :
                    if ch.swapcase() not in seen :
                        nice = False
                        break

                if nice and len(sub) > len(res):
                    res = sub 

        return res
        
