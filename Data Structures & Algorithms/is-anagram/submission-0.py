from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_C = Counter(s)
        r_C = Counter(t)
        return s_C==r_C