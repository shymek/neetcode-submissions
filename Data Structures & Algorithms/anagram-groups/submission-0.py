class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for s in strs:
            key = self.get_key_for(s)
            seen[key] = seen.get(key, []) + [s]
        return list(seen.values())

    def get_key_for(self, s: str) -> tuple:
        result = [0] * 26
        for c in s:
            result[ord(c) - ord("a")] += 1
        return tuple(result)