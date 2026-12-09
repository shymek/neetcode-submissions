class Node:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = Node()
        
    def addWord(self, word: str) -> None:
        curr = self.root
        for l in word:
            if l in curr.children:
                curr = curr.children[l]
            else:
                curr.children[l] = Node()
                curr = curr.children[l]
        curr.is_end = True

    def search(self, word: str) -> bool:
        def dfs(i: int, node: Node):
            if i >= len(word):
                if node.is_end:
                    return True
                else:
                    return False
            letter = word[i]
            if letter == ".":
                return any(dfs(i+1, x) for x in node.children.values())
            else:
                if letter in node.children:
                    return dfs(i+1, node.children[letter])
                else:
                    return False
        return dfs(0, self.root)