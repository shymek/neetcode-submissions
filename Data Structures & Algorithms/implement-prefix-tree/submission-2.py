class Node:
    def __init__(self):
        self.is_end = False
        self.children = {}

class PrefixTree:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
            curr = curr.children[c]
        curr.is_end = True


    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            if not c in curr.children:
                return False
            curr = curr.children[c]
        
        return curr.is_end
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            if not c in curr.children:
                return False
            curr = curr.children[c]

        return True
        
        