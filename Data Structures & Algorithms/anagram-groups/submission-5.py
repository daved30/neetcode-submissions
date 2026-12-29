class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramDict = defaultdict(list)
        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c) - ord('a')] +=  1
            key = tuple(count)
            anagramDict[key].append(word)
        return list(anagramDict.values())