class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        t_dict = {}
        if len(s) != len(t):
            return False
        else:
            for i in range(len(s)):
                if s[i] not in s_dict.keys():
                    s_dict[s[i]] = 1
                else:
                    s_dict[s[i]] += 1
                if t[i] not in t_dict.keys():
                    t_dict[t[i]] = 1
                else:
                    t_dict[t[i]] += 1
            # Check that they are equal
            for k, v in s_dict.items():
                if k not in t_dict.keys() or t_dict[k] != v:
                    return False
        return True

