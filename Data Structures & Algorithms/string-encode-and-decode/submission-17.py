# Optimal: ["Hello","World"] --> "5#Hello5#World" --> ["Hello","World"]
# Encode: O(n+m+n+m), O(n+m+n+m)- res and output
# n for append len, m for append s, n+m for join
# Decode: O(m+n), O(n+m) - m for slicing & n for lengths
class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append('#')
            res.append(s)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res,i = [],0
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            length = int(s[i:j])
            i=j+1
            j=i+length
            res.append(s[i:j])
            i=j
        return res

            

