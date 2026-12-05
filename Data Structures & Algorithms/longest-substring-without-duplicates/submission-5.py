class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        if len(s) == 2:
            if s[0] == s[1]:
                return 1
            else:
                return 2
        if len(s) == 0:
            return 0
        # edge cases handled? 
        # hash map of char -> frequency
        # two pointers
        # we expand until we reach an element that's in the substring
        # then we contract on the left
        # and again we expand to the right
        # until l = r 
        # we track the highest value
        # ---
        # actually it can be a set of chars. If we want to go right and the char is in the set we increase
        # the left pointer so 2 pointers + set
        curr = set()
        lo = 0
        hi = 1
        # hmm not sure if we should start like this but let's go
        curr.add(s[0])
        if s[1] not in curr:
            curr.add(s[1])
        result = len(curr)
        while hi < len(s) - 1:
            # so we go all the way to the right
            if s[hi + 1] in curr:
                # so we increase left
                curr.remove(s[lo])
                lo += 1
            else:
                hi += 1
                curr.add(s[hi])
                result = max(result, len(curr))
        return result