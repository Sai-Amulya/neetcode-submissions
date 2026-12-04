# ["Hello","World"] --> "5,5,#HelloWorld" --> ["Hello","World"]
# Encode: O(n+n+n+m+n), O(m+n)
# n for append sizes, n for append sizes in res, n for extend, m+n for return join final string 
# Decode: O(m+n), O(m+n)
class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        sizes,res = [],[]
        for s in strs:
            sizes.append(len(s))
        for sz in sizes:
            res.append(str(sz))
            res.append(',')
        res.append('#')
        res.extend(strs)
        return ''.join(res)
        
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        sizes,res,i = [],[],0
        while s[i] != "#":
            j = i
            while s[j] != ",":
                j+=1
            sizes.append(int(s[i:j]))
            i=j+1
        i+=1
        for sz in sizes:
            res.append(s[i:i+sz])
            i+=sz
        return res



        
                

      


