class Solution:
    def isPalindrome(self, s: str) -> bool:
        convertedS = ""
        for c in s:
            if c.isalnum():
                convertedS += c.lower()
        return convertedS == convertedS[::-1]
        