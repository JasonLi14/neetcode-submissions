class Solution:
    def isPalindrome(self, s: str) -> bool:
        characters = set(c for c in "abcdefghijklmnopqrstuvwxyz0123456789")
        s = s.lower()
        print(s)
        j = len(s) - 1
        for i in range(len(s)):
            if s[i] in characters:
                while s[j] not in characters:
                    j -= 1
                if s[i] != s[j]:
                    return False
                j -= 1
            if i > j:
                break
        return True