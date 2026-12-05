class TreeNode():
    def __init__(self, char):
        self.char = char
        self.children = {} 
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TreeNode('*') 

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c in cur.children:
                cur = cur.children[c]
            else:
                cur.children[c] = TreeNode(c)
                cur = cur.children[c]

        cur.is_end = True
        
    def search(self, word: str) -> bool:
        def dfs(i: int, node: TreeNode) -> bool:
            if i == len(word):
                return node.is_end
            c = word[i]
            if c == '.':
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            if c not in node.children:
                return False
            return dfs(i + 1, node.children[c])

        return dfs(0, self.root)
         
