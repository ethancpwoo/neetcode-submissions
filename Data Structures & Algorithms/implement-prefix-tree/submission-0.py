class TreeNode():
    def __init__(self, char):
        self.char = char
        self.children = {} 
        self.is_end = False

class PrefixTree:
    def __init__(self):
        self.root = TreeNode('*') 

    def insert(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c in cur.children:
                cur = cur.children[c]
            else:
                cur.children[c] = TreeNode(c)
                cur = cur.children[c]
        cur.is_end = True

    def search(self, word: str) -> bool:
        cur = self.root
        for c in word:
            if c in cur.children:
                cur = cur.children[c]
            else:
                return False
        return cur.is_end
        
    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for c in prefix: 
            if c in cur.children:
                cur = cur.children[c]
            else:
                return False
        return True
        