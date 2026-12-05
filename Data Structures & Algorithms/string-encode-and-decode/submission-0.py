class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            length = len(s)
            result += str(length) + "#" + s
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        curr_digit = ""
        curr_index = 0
        while curr_index < len(s):
            # ok wo we want to iterate until we find "#"
            # then we get a substring of the curr_index + the_numb
            # add it to the list, and so on
            if s[curr_index].isdigit():
                curr_digit += s[curr_index]
                curr_index += 1
            if s[curr_index] == "#":
                # ok now we do this
                how_much = int(curr_digit)
                curr_digit = ""
                start = curr_index + 1
                end = start + how_much
                # now we get a slice 
                result.append(s[start:end])
                curr_index = end
        return result
