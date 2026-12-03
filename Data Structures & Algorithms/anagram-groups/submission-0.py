class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import Counter

        mydict = {}
        for s in strs:
            tmp = frozenset(Counter(s).items())
            if tmp not in mydict:
                mydict[tmp] = [s]
            else:
                mydict[tmp].append(s)
        
        return list(mydict.values())