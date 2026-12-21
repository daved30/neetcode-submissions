class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cA, cB = {}, {}
        for i in s:
            cA[i] = cA.get(i, 0) + 1
        for j in t:
            cB[j] = cB.get(j, 0) + 1
        return cA == cB