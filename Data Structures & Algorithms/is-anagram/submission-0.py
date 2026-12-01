class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        sdict = Counter(s)
        tdict = Counter(t)
        if sdict == tdict:
            return True
        else:
            return False
        