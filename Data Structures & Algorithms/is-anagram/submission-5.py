class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_map = {}
        if len(s) != len(t):
            return False
        for chr in s:
            if count_map.get(chr, 0) == 0:
                count_map[chr] = 1
            else:
                count_map[chr] += 1
        for chr in t:
            if count_map.get(chr, 0) == 0:
                return False
            else:
                count_map[chr] -= 1
        return True
        