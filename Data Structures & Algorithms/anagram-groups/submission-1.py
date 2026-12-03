class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}

        for s in strs:
            x = " ".join(sorted(s))
            group.setdefault(x,[]).append(s)
        return list(group.values()) 
        